
from winotify import Notification, audio


def send_success_notification():
    toast = Notification(
        app_id="Supply Chain Analytics",
        title="ETL Pipeline Successful",
        msg="Supply chain data has been processed successfully.",
        duration="short"
    )

    toast.set_audio(audio.Default, loop=False)
    toast.show()


def send_failure_notification(error_message):
    toast = Notification(
        app_id="Supply Chain Analytics",
        title="ETL Pipeline Failed",
        msg=f"Error: {error_message[:150]}",
        duration="long"
    )

    toast.set_audio(audio.Default, loop=False)
    toast.show()
