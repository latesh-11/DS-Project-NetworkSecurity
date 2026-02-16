import sys
from networksecurity.logging import logger

class NetworkSecurityException(Exception):
    def __int__(self, error_message, error_details:sys):
        self.error_message = error_message
        _,_,exc_tb = error_details.exc_info()
        self.lineno = exc_tb.tb_lineno
        self.file_name = exc_tb.tb_frame.f_code.co_filename

    def __str__(self):
        return "Error occurred in python script: [{0}] line_number: [{1}] error message: [{2}]".format(self.file_name, src.lineno,str(self.error_message))
    
if __name__ =='__main__':
    try:
        logger.logging.info("enter the try block")
    except Exception as e:
        raise NetworkSecurityException(e, sys)