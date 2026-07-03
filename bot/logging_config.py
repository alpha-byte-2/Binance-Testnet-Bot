import logging

def setup_logger():
    """Configures both file and console logging."""
    logger = logging.getLogger('trading_bot')
    logger.setLevel(logging.DEBUG) 

    
    fh = logging.FileHandler('trading_bot.log')
    fh.setLevel(logging.DEBUG)

  
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)

   
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(name)s - %(message)s')
    fh.setFormatter(formatter)
    
   
    console_formatter = logging.Formatter('%(levelname)s: %(message)s')
    ch.setFormatter(console_formatter)

    logger.addHandler(fh)
  

    return logger