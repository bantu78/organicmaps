package app.organicmaps.sdk.bookmarks.data;

import android.content.ContentValues;
import android.content.Context;
import android.content.SharedPreferences;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import java.util.Map;

/** Local NZELA street names persisted transactionally in SQLite. */
public final class StreetNameOverrides
{
  private static final String DB_NAME = "nzela_streets.db";
  private static final int DB_VERSION = 1;
  private static final String TABLE = "street_name_overrides";
  private static final String COL_KEY = "feature_key";
  private static final String COL_NAME = "street_name";
  private static final String COL_GEOMETRY = "geometry";
  private static final String LEGACY_PREFS = "streetfinder_road_names";
  private static final String LEGACY_MIGRATED = "sqlite_migration_complete";
  private static final String KEY_SEPARATOR = "|";

  private StreetNameOverrides() {}

  private static final class Database extends SQLiteOpenHelper
  {
    Database(Context context)
    {
      super(context.getApplicationContext(), DB_NAME, null, DB_VERSION);
    }

    @Override public void onCreate(SQLiteDatabase db)
    {
      db.execSQL("CREATE TABLE " + TABLE + " (" + COL_KEY + " TEXT PRIMARY KEY NOT NULL, " +
                 COL_NAME + " TEXT NOT NULL, " + COL_GEOMETRY + " TEXT NOT NULL)");
    }

    @Override public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion)
    {
      // Versioned migrations will be added here; never discard user-created street names.
    }
  }

  private static Database database(@NonNull Context context)
  {
    Database database = new Database(context);
    migrateLegacyOnce(context, database);
    return database;
  }

  private static synchronized void migrateLegacyOnce(Context context, Database helper)
  {
    SharedPreferences marker = context.getApplicationContext().getSharedPreferences(LEGACY_PREFS, Context.MODE_PRIVATE);
    if (marker.getBoolean(LEGACY_MIGRATED, false))
      return;

    Map<String, ?> legacy = marker.getAll();
    SQLiteDatabase db = helper.getWritableDatabase();
    db.beginTransaction();
    try
    {
      for (Map.Entry<String, ?> entry : legacy.entrySet())
      {
        if (!(entry.getValue() instanceof String) || entry.getKey().endsWith(KEY_SEPARATOR + "geometry"))
          continue;
        String name = ((String) entry.getValue()).trim();
        String geometry = marker.getString(entry.getKey() + KEY_SEPARATOR + "geometry", null);
        if (name.isEmpty() || !isValidGeometry(geometry))
          continue;
        ContentValues values = new ContentValues();
        values.put(COL_KEY, entry.getKey());
        values.put(COL_NAME, name);
        values.put(COL_GEOMETRY, geometry);
        db.insertWithOnConflict(TABLE, null, values, SQLiteDatabase.CONFLICT_IGNORE);
      }
      db.setTransactionSuccessful();
    }
    finally
    {
      db.endTransaction();
    }
    marker.edit().putBoolean(LEGACY_MIGRATED, true).apply();
  }

  @NonNull
  private static String key(@NonNull MapObject road)
  {
    if (!road.hasFeatureIdentity())
      throw new IllegalArgumentException("Street name requires a selected map feature identity");
    String mapName = road.getFeatureMwmName();
    return mapName.length() + ":" + mapName + KEY_SEPARATOR + road.getFeatureMwmVersion()
           + KEY_SEPARATOR + road.getFeatureIndex();
  }

  @NonNull
  private static String encodeGeometry(@NonNull double[] geometry)
  {
    if (geometry.length < 4 || geometry.length % 2 != 0)
      throw new IllegalArgumentException("Selected road has no usable line geometry");
    StringBuilder encoded = new StringBuilder();
    for (int i = 0; i < geometry.length; i += 2)
    {
      double lat = geometry[i];
      double lon = geometry[i + 1];
      if (!Double.isFinite(lat) || !Double.isFinite(lon) || Math.abs(lat) > 90 || Math.abs(lon) > 180)
        throw new IllegalArgumentException("Selected road geometry contains invalid coordinates");
      if (encoded.length() > 0)
        encoded.append(',');
      encoded.append(Double.toString(lat)).append(',').append(Double.toString(lon));
    }
    return encoded.toString();
  }

  private static boolean isValidGeometry(@Nullable String encoded)
  {
    if (encoded == null || encoded.isEmpty())
      return false;
    String[] values = encoded.split(",");
    if (values.length < 4 || values.length % 2 != 0)
      return false;
    try
    {
      for (int i = 0; i < values.length; i += 2)
      {
        double lat = Double.parseDouble(values[i]);
        double lon = Double.parseDouble(values[i + 1]);
        if (!Double.isFinite(lat) || !Double.isFinite(lon) || Math.abs(lat) > 90 || Math.abs(lon) > 180)
          return false;
      }
      return true;
    }
    catch (NumberFormatException e)
    {
      return false;
    }
  }

  public static void put(@NonNull Context context, @NonNull MapObject road, @NonNull String streetName)
  {
    String name = streetName.trim();
    if (name.isEmpty())
      throw new IllegalArgumentException("Street name must not be empty");
    String featureKey = key(road);
    double[] roadGeometry = road.getFeatureGeometry();
    if (roadGeometry == null)
      throw new IllegalArgumentException("Selected road geometry is unavailable");
    String geometry = encodeGeometry(roadGeometry);
    ContentValues values = new ContentValues();
    values.put(COL_KEY, featureKey);
    values.put(COL_NAME, name);
    values.put(COL_GEOMETRY, geometry);
    Database helper = database(context);
    try
    {
      helper.getWritableDatabase().insertWithOnConflict(TABLE, null, values, SQLiteDatabase.CONFLICT_REPLACE);
    }
    finally
    {
      helper.close();
    }
  }

  @Nullable
  public static String get(@NonNull Context context, @NonNull MapObject road)
  {
    if (!road.hasFeatureIdentity())
      return null;
    Database helper = database(context);
    try (Cursor cursor = helper.getReadableDatabase().query(TABLE, new String[] {COL_NAME},
        COL_KEY + "=?", new String[] {key(road)}, null, null, null))
    {
      return cursor.moveToFirst() ? cursor.getString(0) : null;
    }
    finally
    {
      helper.close();
    }
  }

  @Nullable
  public static double[] getGeometry(@NonNull Context context, @NonNull MapObject road)
  {
    if (!road.hasFeatureIdentity())
      return null;
    Database helper = database(context);
    try (Cursor cursor = helper.getReadableDatabase().query(TABLE, new String[] {COL_GEOMETRY},
        COL_KEY + "=?", new String[] {key(road)}, null, null, null))
    {
      if (!cursor.moveToFirst())
        return null;
      String[] values = cursor.getString(0).split(",");
      double[] geometry = new double[values.length];
      for (int i = 0; i < values.length; ++i)
        geometry[i] = Double.parseDouble(values[i]);
      return geometry;
    }
    finally
    {
      helper.close();
    }
  }

  public static void remove(@NonNull Context context, @NonNull MapObject road)
  {
    if (!road.hasFeatureIdentity())
      return;
    Database helper = database(context);
    try
    {
      helper.getWritableDatabase().delete(TABLE, COL_KEY + "=?", new String[] {key(road)});
    }
    finally
    {
      helper.close();
    }
  }

  @NonNull
  public static String toKml(@NonNull Context context)
  {
    StringBuilder kml = new StringBuilder();
    kml.append("<?xml version=\"1.0\" encoding=\"UTF-8\"?>")
       .append("<kml xmlns=\"http://www.opengis.net/kml/2.2\"><Document>")
       .append("<name>NZELA — Noms personnalisés</name>")
       .append("<Style id=\"streetLabel\"><LineStyle><color>00000000</color><width>0</width></LineStyle></Style>");

    Database helper = database(context);
    try (Cursor cursor = helper.getReadableDatabase().query(TABLE,
        new String[] {COL_NAME, COL_GEOMETRY}, null, null, null, null, COL_KEY))
    {
      while (cursor.moveToNext())
      {
        String name = cursor.getString(0);
        String encoded = cursor.getString(1);
        if (!isValidGeometry(encoded))
          continue;
        StringBuilder coordinates = new StringBuilder();
        String[] values = encoded.split(",");
        for (int i = 0; i < values.length; i += 2)
        {
          if (coordinates.length() > 0)
            coordinates.append(' ');
          coordinates.append(values[i + 1]).append(',').append(values[i]).append(",0");
        }
        kml.append("<Placemark><name>SF:").append(escapeXml(name))
           .append("</name><styleUrl>#streetLabel</styleUrl><LineString><tessellate>1</tessellate><coordinates>")
           .append(coordinates).append("</coordinates></LineString></Placemark>");
      }
    }
    finally
    {
      helper.close();
    }
    return kml.append("</Document></kml>").toString();
  }

  @NonNull
  private static String escapeXml(@NonNull String value)
  {
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                .replace("\"", "&quot;").replace("'", "&apos;");
  }

  public static int count(@NonNull Context context)
  {
    Database helper = database(context);
    try (Cursor cursor = helper.getReadableDatabase().rawQuery("SELECT COUNT(*) FROM " + TABLE, null))
    {
      return cursor.moveToFirst() ? cursor.getInt(0) : 0;
    }
    finally
    {
      helper.close();
    }
  }
}
