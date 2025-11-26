class QueueItem:
    def __init__(self, name, version):
        self.name = name
        self.version = version
        self.processed = False
        self.result = None
