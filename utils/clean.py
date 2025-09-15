import os
import re

def remove_lines_with_phrases_and_pattern(input_path, output_path, phrases, regex_patterns):
    """Remove lines containing any of the given phrases or matching any regex pattern from the input file and write to output file."""
    compiled_patterns = [re.compile(p) for p in regex_patterns]
    with open(input_path, 'r', encoding='utf-8') as infile, open(output_path, 'w', encoding='utf-8') as outfile:
        for line in infile:
            if any(phrase in line for phrase in phrases):
                continue
            if any(p.search(line) for p in compiled_patterns):
                continue
            outfile.write(line)


def clean_catalog():
    input_file = os.path.join(os.path.dirname(__file__), '../data/ocp/ARO.7255068686984152404.catalog-operator-679c4bf55-67lz2.current.log')
    output_file = input_file + '.cleaned'
    phrases = [
        'searching for current pods',
        'evaluating current pod',
        'checked registry server health',
        'requeuing registry server sync based on polling interval',
        'registry state good',
        'requeueing registry server for catalog update check: update pod not yet ready',
        'resolving sources',
        'checking if subscriptions need update',
    ]
    # Regex: of <*> pods matching label selector, <*> have the correct images and matching hash
    regex_patterns = [
        r"of .* pods matching label selector, .* have the correct images and matching hash"
    ]
    remove_lines_with_phrases_and_pattern(input_file, output_file, phrases, regex_patterns)


def clean_certmanager():
    input_file = os.path.join(os.path.dirname(__file__), '../data/ocp/MC.5833501650388022471.cert-manager-6677948d86-cs6qq.current.log')
    output_file = input_file + '.cleaned'
    phrases = [
        'syncing item',
        'finished processing work item',
        'checking if self signed certificate requests reference secret',
        'ensuring issuer type matches this controller',
    ]
    
    regex_patterns = [
    ]
    remove_lines_with_phrases_and_pattern(input_file, output_file, phrases, regex_patterns)


def clean_networkoperator():
    input_files = [
        os.path.join(os.path.dirname(__file__), '../data/ocp/MC.5833501650388022471.network-operator-7676fbf878-8lcd7.current.log'),
        os.path.join(os.path.dirname(__file__), '../data/ocp/OSD.1764923573184104925.network-operator-5cf7b867cb-sg9pt.current.log')
    ]

    # lines containing phrase
    phrases = [
        'successful reconciliation',
    ]

    # lines containing regex patterns
    regex_patterns = [
        r"The check .* -n openshift-network-diagnostics is applied",
        r"Apply / Create of .*\s.*\s.* was successful",
        r"reconciling .* .* .*",
        r"Reconciling .* .*"
    ]

    for input_file in input_files:
        output_file = input_file + '.cleaned'
        remove_lines_with_phrases_and_pattern(input_file, output_file, phrases, regex_patterns)


if __name__ == "__main__":
    clean_networkoperator()