import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/i-k-saaim/Desktop/fern_simulator/fern_ws/src/fern_rqt/install/fern_rqt'
