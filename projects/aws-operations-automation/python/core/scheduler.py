"""Task Scheduler"""
import schedule
import time
import logging

class Scheduler:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def schedule_daily(self, time_str, job_func, *args):
        schedule.every().day.at(time_str).do(job_func, *args)
        self.logger.info(f"Scheduled daily job at {time_str}")
    
    def schedule_hourly(self, job_func, *args):
        schedule.every().hour.do(job_func, *args)
        self.logger.info("Scheduled hourly job")
    
    def run(self):
        self.logger.info("Scheduler running...")
        while True:
            schedule.run_pending()
            time.sleep(60)
