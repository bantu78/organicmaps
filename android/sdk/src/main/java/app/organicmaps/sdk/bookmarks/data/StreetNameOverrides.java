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

  /** Number of locally named road features; useful for settings and diagnostics. */
  public static int count(@NonNull Context context)
  {
    int count = 0;
    for (Map.Entry<String, ?> entry : preferences(context).getAll().entrySet())
      if (entry.getValue() instanceof String && !((String) entry.getValue()).trim().isEmpty())
        count++;
    return count;
  }
}
