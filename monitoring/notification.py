
import sys


def send_success_notification():

    # Windows desktop notifications only
    if sys.platform != "win32":
        print("Windows notification skipped: non-Windows system")
        return

    from winotify import Notification, audio

    toast = Notification(
        app_id="Supply Chain Analytics",
        title="ETL Pipeline Successful",
        msg="Supply chain data has been processed successfully.",
        duration="short"
    )

    toast.set_audio(audio.Default, loop=False)
    toast.show()


def send_failure_notification(error_message):

    # Windows desktop notifications only
    if sys.platform != "win32":
        print("Windows notification skipped: non-Windows system")
        return

    from winotify import Notification, audio

    toast = Notification(
        app_id="Supply Chain Analytics",
        title="ETL Pipeline Failed",
        msg=f"Error: {error_message[:150]}",
        duration="long"
    )

    toast.set_audio(audio.Default, loop=False)
    toast.show()
