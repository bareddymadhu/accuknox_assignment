import time
import threading

from django.db import transaction

from .models import DemoItem


# QUESTION 1: Are Django signals synchronous by default?

def test_synchronous_signal():

    print("\n========== QUESTION 1 ==========")

    start = time.time()

    print("Before creating object")

    DemoItem.objects.create(name="sync-test")

    print("After creating object")

    end = time.time()

    print("Total execution time:",
          round(end - start, 2), "seconds")


# QUESTION 2: Do signals run in the same thread?

def test_thread_signal():

    print("\n========== QUESTION 2 ==========")

    caller_thread = threading.get_ident()

    print("Caller Thread ID:", caller_thread)

    DemoItem.objects.create(name="thread-test")

    print("Object creation completed")


# QUESTION 3: Do signals run in the same database transaction?

def test_transaction_signal():

    print("\n========== QUESTION 3 ==========")

    # Test 1: Inside transaction.atomic()

    print("\n--- INSIDE ATOMIC ---")

    try:

        with transaction.atomic():

            DemoItem.objects.create(name="rollback-test")

    except Exception as e:

        print("Exception:", e)

    exists = DemoItem.objects.filter(
        name="rollback-test"
    ).exists()

    print("Record exists:", exists)


    # Test 2: Outside transaction.atomic()

    print("\n--- OUTSIDE ATOMIC ---")

    try:

        DemoItem.objects.create(name="persist-test")

    except Exception as e:

        print("Exception:", e)

    exists = DemoItem.objects.filter(
        name="persist-test"
    ).exists()

    print("Record exists:", exists)