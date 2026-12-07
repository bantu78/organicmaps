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

/** Imports verified StreetFinder road paths as invisible tracks with path-aligned names. */
final class StreetFinderRoadLabelsImporter
{
  private static final String TAG = "StreetFinderRoadLabels";
  private static final String PREFS = "streetfinder_road_labels";
  private static final String PREF_IMPORTED = "poto_poto_road_labels_v2_imported";
  private static final String CATEGORY_PREFIX = "StreetFinder — Libellés Poto-Poto";
  private static final String CATEGORY_NAME = "StreetFinder — Libellés Poto-Poto v2";
  private static final String ASSET_NAME = "poto_poto_street_labels.kml";

  private StreetFinderRoadLabelsImporter() {}

  static void importIfNeeded(Activity activity)
  {
    SharedPreferences prefs = activity.getSharedPreferences(PREFS, Activity.MODE_PRIVATE);
    if (prefs.getBoolean(PREF_IMPORTED, false))
      return;

    boolean hasCurrentCategory = false;
    for (BookmarkCategory category : BookmarkManager.INSTANCE.getCategories())
    {
      if (category.getName().startsWith(CATEGORY_PREFIX) ||
          "StreetFinder — Poto-Poto".equals(category.getName()))
      {
        boolean constCurrentVersion = CATEGORY_NAME.equals(category.getName());
        category.setVisibility(constCurrentVersion);
        hasCurrentCategory |= constCurrentVersion;
      }
    }
    if (hasCurrentCategory)
    {
      prefs.edit().putBoolean(PREF_IMPORTED, true).apply();
      return;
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
      Log.e(TAG, "Unable to copy bundled StreetFinder road paths", e);
      return;
    }

    // Native bookmark import creates track geometry. The renderer recognizes the SF: prefix
    // and draws only the road name along that geometry, never the track stroke or its endpoints.
    BookmarkManager.INSTANCE.loadBookmarksFile(target.getAbsolutePath(), false);
    prefs.edit().putBoolean(PREF_IMPORTED, true).apply();
    Log.i(TAG, "Started importing bundled StreetFinder path labels from " + target);
  }
}
