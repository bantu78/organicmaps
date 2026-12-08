package app.organicmaps;

import android.app.Activity;
import android.content.Context;
import android.os.Handler;
import android.os.Looper;
import android.util.Log;
import androidx.annotation.MainThread;
import app.organicmaps.sdk.bookmarks.data.BookmarkCategory;
import app.organicmaps.sdk.bookmarks.data.BookmarkManager;
import app.organicmaps.sdk.bookmarks.data.StreetNameOverrides;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.lang.ref.WeakReference;
import java.nio.charset.StandardCharsets;

/** Rebuilds the single KML overlay used to render user-assigned street names. */
public final class StreetFinderCustomLabels
{
  private static final String TAG = "StreetFinderCustomLabels";
  private static final String CATEGORY_NAME = "StreetFinder — Noms personnalisés";
  private static final String FILE_NAME = "streetfinder_custom_road_labels.kml";
  private static final Handler MAIN = new Handler(Looper.getMainLooper());

  private static boolean sListenerRegistered;
  private static boolean sRefreshPending;
  private static WeakReference<Activity> sActivity = new WeakReference<>(null);

  private static final BookmarkManager.BookmarksLoadingListener LOADING_LISTENER =
      new BookmarkManager.BookmarksLoadingListener()
      {
        @Override public void onBookmarksLoadingFinished()
        {
          runPendingRefresh();
        }

        @Override public void onBookmarksFileImportSuccessful()
        {
          runPendingRefresh();
        }

        @Override public void onBookmarksFileImportFailed()
        {
          Log.e(TAG, "Custom road-label KML import failed; keeping SQLite data for retry");
          runPendingRefresh();
        }
      };

  private StreetFinderCustomLabels() {}

  public static void refresh(Activity activity)
  {
    if (Looper.myLooper() != Looper.getMainLooper())
    {
      MAIN.post(() -> refresh(activity));
      return;
    }

    sActivity = new WeakReference<>(activity);
    BookmarkManager manager = BookmarkManager.INSTANCE;
    ensureListener(manager);

    // The native bookmark importer is asynchronous. Never replace its source file, delete its
    // category, or start another import until its completion callback has arrived.
    if (manager.isAsyncBookmarksLoadingInProgress())
    {
      sRefreshPending = true;
      return;
    }

    sRefreshPending = false;
    rebuildAndLoad(activity, manager);
  }

  private static void ensureListener(BookmarkManager manager)
  {
    if (sListenerRegistered)
      return;
    manager.addLoadingListener(LOADING_LISTENER);
    sListenerRegistered = true;
  }

  private static void runPendingRefresh()
  {
    if (!sRefreshPending)
      return;
    MAIN.post(() -> {
      if (!sRefreshPending)
        return;
      Activity activity = sActivity.get();
      if (activity == null || activity.isFinishing() || activity.isDestroyed())
        return;
      refresh(activity);
    });
  }

  @MainThread
  private static void rebuildAndLoad(Activity activity, BookmarkManager manager)
  {
    File target = new File(activity.getFilesDir(), FILE_NAME);
    if (StreetNameOverrides.count(activity) == 0)
    {
      deleteCustomCategories(manager);
      if (target.exists() && !target.delete())
        Log.w(TAG, "Unable to remove empty custom road-label file");
      return;
    }

    try (FileOutputStream output = new FileOutputStream(target, false))
    {
      output.write(StreetNameOverrides.toKml(activity).getBytes(StandardCharsets.UTF_8));
      output.getFD().sync();
    }
    catch (IOException | RuntimeException e)
    {
      Log.e(TAG, "Unable to write custom road-label KML", e);
      return;
    }

    deleteCustomCategories(manager);
    manager.loadBookmarksFile(target.getAbsolutePath(), false);
  }

  private static void deleteCustomCategories(BookmarkManager manager)
  {
    // Copy first: deleting a category invalidates the native category/cache snapshot.
    for (BookmarkCategory category : new java.util.ArrayList<>(manager.getCategories()))
    {
      if (CATEGORY_NAME.equals(category.getName()))
        manager.deleteCategory(category.getId());
    }
  }
}
