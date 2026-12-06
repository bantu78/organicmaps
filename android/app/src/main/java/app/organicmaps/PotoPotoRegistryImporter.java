package app.organicmaps;

import android.app.Activity;
import android.content.SharedPreferences;
import android.util.Log;
import app.organicmaps.sdk.bookmarks.data.BookmarkCategory;
import app.organicmaps.sdk.bookmarks.data.BookmarkManager;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;

/** Imports the bundled Poto-Poto registry points into Organic Maps as a visible bookmark category. */
final class PotoPotoRegistryImporter
{
  private static final String TAG = "PotoPotoRegistry";
  private static final String PREFS = "streetfinder_registry";
  private static final String PREF_IMPORTED = "poto_poto_kml_imported";
  private static final String CATEGORY_NAME = "StreetFinder — Poto-Poto";
  private static final String ASSET_NAME = "poto_poto_streetfinder.kml";

  private PotoPotoRegistryImporter() {}

  static void importIfNeeded(Activity activity)
  {
    SharedPreferences prefs = activity.getSharedPreferences(PREFS, Activity.MODE_PRIVATE);
    if (prefs.getBoolean(PREF_IMPORTED, false))
      return;

    for (BookmarkCategory category : BookmarkManager.INSTANCE.getCategories())
    {
      if (CATEGORY_NAME.equals(category.getName()))
      {
        category.setVisibility(true);
        prefs.edit().putBoolean(PREF_IMPORTED, true).apply();
        return;
      }
    }

    File target = new File(activity.getFilesDir(), ASSET_NAME);
    try (InputStream input = activity.getAssets().open(ASSET_NAME);
         FileOutputStream output = new FileOutputStream(target))
    {
      byte[] buffer = new byte[8192];
      int count;
      while ((count = input.read(buffer)) != -1)
        output.write(buffer, 0, count);
    }
    catch (IOException e)
    {
      Log.e(TAG, "Unable to copy bundled Poto-Poto KML", e);
      return;
    }

    // Organic Maps' native bookmark importer parses KML and renders the placemarks on the map.
    BookmarkManager.INSTANCE.loadBookmarksFile(target.getAbsolutePath(), false);
    prefs.edit().putBoolean(PREF_IMPORTED, true).apply();
    Log.i(TAG, "Started importing bundled Poto-Poto registry points from " + target);
  }
}
