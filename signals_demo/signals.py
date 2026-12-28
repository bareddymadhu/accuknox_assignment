import time
import threading

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import DemoItem


@receiver(post_save, sender=DemoItem)
def demo_receiver(sender, instance, created, **kwargs):

    # QUESTION 1: Synchronous execution
    if instance.name == "sync-test":

        print("Q1: Signal receiver started")

        time.sleep(3)

        print("Q1: Signal receiver finished")


    # QUESTION 2: Same thread execution
    elif instance.name == "thread-test":

        print(
            "Q2: Receiver Thread ID:",
            threading.get_ident()
        )


    # QUESTION 3: Transaction rollback
    elif instance.name == "rollback-test":

        print("Q3: Raising exception inside atomic block")

        raise Exception("Intentional rollback exception")


    # QUESTION 3: Autocommit behavior
    elif instance.name == "persist-test":

        print("Q3: Raising exception outside atomic block")

        raise Exception("Intentional exception outside atomic block")