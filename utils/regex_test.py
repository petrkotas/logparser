import re

log_string = '<DateTime> <LevelDate> <Time> <Number> <Component>] <Content>'

def generate_logformat_regex(logformat):
        """
        Function to generate regular expression to split log messages

        """
        headers = []
        splitters = re.split(r"(<[^<>]+>)", logformat)
        print(splitters)
        regex = ""
        for k in range(len(splitters)):
            if k % 2 == 0:
                splitter = re.sub(r" +", r"\\s+", splitters[k])
                regex += splitter
            else:
                header = splitters[k].strip("<").strip(">")
                regex += "(?P<%s>.*?)" % header
                headers.append(header)
        regex_string = "^" + regex + "$"
        return regex_string

if __name__ == "__main__":
    logformat = log_string
    regex = generate_logformat_regex(logformat)
    print("Generated Regex:", regex)

    