package app.organicmaps;

import android.app.Activity;
import android.util.Log;
import app.organicmaps.sdk.bookmarks.data.BookmarkCategory;
import app.organicmaps.sdk.bookmarks.data.BookmarkManager;
import app.organicmaps.sdk.bookmarks.data.StreetNameOverrides;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;

/** Rebuilds the invisible KML path layer used to render user-assigned street names. */
public final class StreetFinderCustomLabels
{
  private static final String TAG = "StreetFinderCustomLabels";
  private static final String CATEGORY_NAME = "StreetFinder — Noms personnalisés";
  private static final String FILE_NAME = "streetfinder_custom_road_labels.kml";

  private StreetFinderCustomLabels() {}

  public static void refresh(Activity activity)
  {
    File target = new File(activity.getFilesDir(), FILE_NAME);
    try (FileOutputStream output = new FileOutputStream(target))
    {
      output.write(StreetNameOverrides.toKml(activity).getBytes(StandardCharsets.UTF_8));
    }
    catch (IOException e)
    {
      Log.e(TAG, "Unable to write custom road labels", e);
      return;
    }

    BookmarkManager manager = BookmarkManager.INSTANCE;
    for (BookmarkCategory category : manager.getCategories())
    {
      if (CATEGORY_NAME.equals(category.getName()))
        manager.deleteCategory(category.getId());
    }

    if (StreetNameOverrides.count(activity) > 0)
      manager.loadBookmarksFile(target.getAbsolutePath(), false);
    else if (target.exists() && !target.delete())
      Log.w(TAG, "Unable to remove empty custom road-label file");
  }
}
