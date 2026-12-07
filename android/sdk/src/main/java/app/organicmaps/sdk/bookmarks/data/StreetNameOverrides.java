package app.organicmaps.sdk.bookmarks.data;

import android.content.Context;
import android.content.SharedPreferences;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import java.util.Map;

/**
 * Local StreetFinder names attached to an exact map feature revision.
 *
 * <p>A feature index is not stable across regenerated map data. The map name and version are
 * therefore part of the key: after a map update an old override is deliberately not applied to
 * a potentially different road. A later migration can remap overrides using geometry matching.</p>
 */
public final class StreetNameOverrides
{
  private static final String PREFS_NAME = "streetfinder_road_names";
  private static final String KEY_SEPARATOR = "|";

  private StreetNameOverrides() {}

  @NonNull
  private static SharedPreferences preferences(@NonNull Context context)
  {
    return context.getApplicationContext().getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
  }

  @NonNull
  private static String key(@NonNull MapObject road)
  {
    if (!road.hasFeatureIdentity())
      throw new IllegalArgumentException("Street name can only be assigned to a selected map feature");
    // Length-prefix the map name so separators inside a name cannot create ambiguous keys.
    String mwmName = road.getFeatureMwmName();
    return mwmName.length() + ":" + mwmName + KEY_SEPARATOR + road.getFeatureMwmVersion()
           + KEY_SEPARATOR + road.getFeatureIndex();
  }

  /** Saves or replaces a local name for the exact selected road feature. */
  public static void put(@NonNull Context context, @NonNull MapObject road, @NonNull String streetName)
  {
    String normalizedName = streetName.trim();
    if (normalizedName.isEmpty())
      throw new IllegalArgumentException("Street name must not be empty");
    double[] geometry = road.getFeatureGeometry();
    if (geometry == null || geometry.length < 4 || geometry.length % 2 != 0)
      throw new IllegalArgumentException("Selected road has no usable line geometry");

    StringBuilder encodedGeometry = new StringBuilder();
    for (double coordinate : geometry)
    {
      if (encodedGeometry.length() > 0)
        encodedGeometry.append(',');
      encodedGeometry.append(Double.toString(coordinate));
    }

    preferences(context).edit()
        .putString(key(road), normalizedName)
        .putString(geometryKey(road), encodedGeometry.toString())
        .apply();
  }

  /** Returns the saved local name, or null when this exact map feature has no override. */
  @Nullable
  public static String get(@NonNull Context context, @NonNull MapObject road)
  {
    if (!road.hasFeatureIdentity())
      return null;
    return preferences(context).getString(key(road), null);
  }

  /** Returns the stored road geometry as alternating latitude/longitude values. */
  @Nullable
  public static double[] getGeometry(@NonNull Context context, @NonNull MapObject road)
  {
    if (!road.hasFeatureIdentity())
      return null;

    String encoded = preferences(context).getString(geometryKey(road), null);
    if (encoded == null || encoded.isEmpty())
      return null;

    String[] values = encoded.split(",");
    if (values.length < 4 || values.length % 2 != 0)
      return null;

    double[] geometry = new double[values.length];
    try
    {
      for (int i = 0; i < values.length; ++i)
        geometry[i] = Double.parseDouble(values[i]);
    }
    catch (NumberFormatException e)
    {
      return null;
    }
    return geometry;
  }

  private static String geometryKey(@NonNull MapObject road)
  {
    return key(road) + "|geometry";
  }

  /** Removes the local override and its saved geometry. */
  public static void remove(@NonNull Context context, @NonNull MapObject road)
  {
    if (road.hasFeatureIdentity())
      preferences(context).edit().remove(key(road)).remove(geometryKey(road)).apply();
  }

  /** Builds an invisible KML path layer consumed by Organic Maps' SF: path-text renderer. */
  @NonNull
  public static String toKml(@NonNull Context context)
  {
    StringBuilder kml = new StringBuilder();
    kml.append("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n")
       .append("<kml xmlns=\"http://www.opengis.net/kml/2.2\"><Document>")
       .append("<name>StreetFinder — Noms personnalisés</name>")
       .append("<Style id=\"streetLabel\"><LineStyle><color>00000000</color><width>0</width></LineStyle></Style>");

    for (Map.Entry<String, ?> entry : preferences(context).getAll().entrySet())
    {
      if (!(entry.getValue() instanceof String) || entry.getKey().endsWith("|geometry"))
        continue;

      String name = ((String) entry.getValue()).trim();
      String encoded = preferences(context).getString(entry.getKey() + "|geometry", null);
      if (name.isEmpty() || encoded == null)
        continue;

      String[] values = encoded.split(",");
      if (values.length < 4 || values.length % 2 != 0)
        continue;

      StringBuilder coordinates = new StringBuilder();
      boolean valid = true;
      try
      {
        for (int i = 0; i < values.length; i += 2)
        {
          double lat = Double.parseDouble(values[i]);
          double lon = Double.parseDouble(values[i + 1]);
          if (!Double.isFinite(lat) || !Double.isFinite(lon) || Math.abs(lat) > 90 || Math.abs(lon) > 180)
          {
            valid = false;
            break;
          }
          if (coordinates.length() > 0)
            coordinates.append(' ');
          coordinates.append(lon).append(',').append(lat).append(",0");
        }
      }
      catch (NumberFormatException e)
      {
        valid = false;
      }

      if (!valid)
        continue;

      kml.append("<Placemark><name>SF:").append(escapeXml(name))
         .append("</name><styleUrl>#streetLabel</styleUrl><LineString><tessellate>1</tessellate><coordinates>")
         .append(coordinates).append("</coordinates></LineString></Placemark>");
    }

    return kml.append("</Document></kml>").toString();
  }

  @NonNull
  private static String escapeXml(@NonNull String value)
  {
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                .replace("\"", "&quot;").replace("'", "&apos;");
  }

  /** Number of locally named road features; useful for settings and diagnostics. */
  public static int count(@NonNull Context context)
  {
    int count = 0;
    for (Map.Entry<String, ?> entry : preferences(context).getAll().entrySet())
      if (!entry.getKey().endsWith("|geometry") && entry.getValue() instanceof String && !((String) entry.getValue()).trim().isEmpty())
        count++;
    return count;
  }
}
