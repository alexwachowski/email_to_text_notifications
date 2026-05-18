TARGET_SENDER = "startplaying"

def should_notify(sender):
    print("target in sender? ", TARGET_SENDER in sender)
    return TARGET_SENDER in sender