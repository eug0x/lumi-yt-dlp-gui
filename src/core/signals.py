# src/core/signals.py

from PySide6.QtCore import QObject, Signal

class WorkerSignals(QObject):

    progress = Signal(int)
    
    status = Signal(str)
    
    log = Signal(str)
    
    finished = Signal(bool)