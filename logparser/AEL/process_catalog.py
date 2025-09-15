#!/usr/bin/env python

import sys
sys.path.append('../../')
from logparser.AEL import LogParser

input_dir     = '../../data/ocp/' # The input directory of log file
output_dir    = 'demo_result/' # The output directory of parsing results
log_file      = 'ARO.7255068686984152404.catalog-operator-679c4bf55-67lz2.current.log' # The input log file name
# log_format    = '<DateTime> <DateTime> <Level> <Msg> <Component>: <Content>' # catalog format

# Pattern                                                                          | Count
# ------------------------------------------------------------------------------------------
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL id=VAL | 62267
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL correctHash=VAL correctImages=VAL current-pod.name=VAL current-pod.namespace=VAL id=VAL | 32901
# time=STR level=VAL msg=STR id=VAL namespace=VAL                                  | 23304
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL health=VAL id=VAL | 8210 
# time=STR level=VAL msg=STR                                                       | 664  
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL error=STR id=VAL | 72   
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL id=VAL selector=STR | 44   
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL id=VAL serving-pod.name=VAL | 27   
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL id=VAL live-pod.name=VAL live-pod.namespace=VAL | 27   
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL id=VAL | 7    
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL correctHash=VAL correctImages=VAL current-pod.name=VAL current-pod.namespace=VAL id=VAL | 4    
# time=STR level=VAL msg=STR id=VAL namespace=VAL                                  | 3    
# time=STR level=VAL msg=STR catalogsource.name=VAL catalogsource.namespace=VAL health=VAL id=VAL | 1
log_formats = [
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> name=<Name> namespace=<Namespace> id=<ID>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> correctHash=<CorrectHash> correctImages=<CorrectImages> current-pod.name=<CurrentPodName> current-pod.namespace=<CurrentPodNamespace> id=<ID>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> id=<ID> namespace=<Namespace>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> health=<Health> id=<ID>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> error=<Error> id=<ID>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> id=<ID> selector=<Selector>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> id=<ID> serving-pod.name=<ServingPodName>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> id=<ID> live-pod.name=<LivePodName> live-pod.namespace=<LivePodNamespace>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> id=<ID>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> correctHash=<CorrectHash> correctImages=<CorrectImages> current-pod.name=<CurrentPodName> current-pod.namespace=<CurrentPodNamespace> id=<ID>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> id=<ID> namespace=<Namespace>',
    '<DateTime> time=<DateTime> level=<Level> msg=<Msg> catalogsource.name=<Name> catalogsource.namespace=<Namespace> health=<Health> id=<ID>',
    '<DateTime> <Level> <Time> <Number> <Component>:<Line>] <Action> <Json> <StatusWord>: <Msg>',
]
minEventCount = 2 # The minimum number of events in a bin
merge_percent = 0.5 # The percentage of different tokens
regex         = [
    r'time="\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z"', # Matches time="2025-05-28T15:39:18Z"
    r'(/|)([0-9]+\.){3}[0-9]+(:[0-9]+|)(:|)', # IP
    r'(?<=[^A-Za-z0-9])(\-?\+?\d+)(?=[^A-Za-z0-9])|[0-9]+$', # Numbers
] # Regular expression list for optional preprocessing (default: [])

parser = LogParser(input_dir, output_dir, log_formats, rex=regex,
                   minEventCount=minEventCount, merge_percent=merge_percent)
parser.parse(log_file)
