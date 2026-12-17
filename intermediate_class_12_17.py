# keep print() for simple outputs; use logging to track activity. 

print('program started')
print('processing data')
print('program completed')

# only prints the output to the console.... what if we want to know when the program started and completed? 
# we can use logging module to record the activity of the program and can provide timestamps.
# first, import the logging module and set the logging level to INFO -- means we want to display info-level messages.
# force = true means that we want to override any existing logging configuration and apply our own settings. 

import logging
logging.basicConfig(level=logging.INFO, force=True)
logging.info('program started')

# five logging levels: DEBUG (detailed steps while troubleshooting), INFO (normal program activity),
# WARNING (potential issues), ERROR (an operation failed), CRITICAL (critical issues)

logging.basicConfig(level=logging.INFO, force=True)
logging.debug('Checking data quality')  # this will not be displayed because the logging level is set to INFO
logging.info('load started')
logging.warning('Missing value')

print(f'\n logging level is set to: {logging.getLogger().getEffectiveLevel()}')  # this will display the logging level

logging.basicConfig(level=logging.DEBUG, force=True)
logging.debug('Checking data quality')
logging.error('file not found')
logging.critical('system unavailable')  
logging.info('load started')
logging.warning('Missing value')

logging.basicConfig(level=logging.WARNING, force=True)
logging.debug('initial data quality check')  # this will not be displayed because the logging level is set to WARNING
logging.info('data load started')  # this will not be displayed because the logging level is set to WARNING
logging.warning('Missing data value')  # this will be displayed because the logging level is set to WARNING


def check_name(name):
    if len(name) < 3:
        return 'invalid name'   
    if not name.isalpha():
        return 'invalid name'
    return 'valid name'
print(check_name('Jo'))  # this will return 'invalid name'
print(check_name('John'))  # this will return 'valid name'


import logging
logging.basicConfig(level=logging.DEBUG, force=True)
def check_name_with_logs(name):
    if len(name) < 3:
        logging.debug('invalid name: name is too short')
        return 'invalid name'   
    if not name.isalpha():
        logging.debug('invalid name: name contains non-alphabetic characters')
        return 'invalid name'
    logging.info('valid name')
    return 'valid name'
print(check_name_with_logs('Jo'))  # this will log a debug message and return 'invalid name'
print(check_name_with_logs('John'))  # this will log an info message and return 'valid name'
print(check_name_with_logs('John123'))  # this will log a debug message

