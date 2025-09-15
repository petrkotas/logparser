#!/usr/bin/env python

import sys
sys.path.append('../../')
from logparser.AEL import LogParser

input_dir     = '../../data/ocp/' # The input directory of log file
output_dir    = 'demo_result/' # The output directory of parsing results
# log_file      = 'OSD.1764923573184104925.network-operator-5cf7b867cb-sg9pt.current.log' # The input log file name
log_file      = 'MC.5833501650388022471.network-operator-7676fbf878-8lcd7.current.log' # The input log file name
# Pattern                                                                          | Count
# ------------------------------------------------------------------------------------------
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL id=VAL | 62267
log_formats = [
    '<DateTime> <LevelDate> <Time> <Number> <Component>] <Content>',
    '<DateTime> <LevelDate> <Time> <Content>',
]
minEventCount = 2 # The minimum number of events in a bin
merge_percent = 0.5 # The percentage of different tokens
regex         = [
    r'\s(?:\d{2}:\d{2}:\d{2}\.\d{6})\s', # Matches  09:01:57.677383
    r'(/|)([0-9]+\.){3}[0-9]+(:[0-9]+|)(:|)', # IP
    r'(?<=[^A-Za-z0-9])(\-?\+?\d+)(?=[^A-Za-z0-9])|[0-9]+$', # Numbers
] # Regular expression list for optional preprocessing (default: [])

parser = LogParser(input_dir, output_dir, log_formats, rex=regex,
                   minEventCount=minEventCount, merge_percent=merge_percent)
parser.parse(log_file)
