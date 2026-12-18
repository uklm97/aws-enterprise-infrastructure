#!/usr/bin/env python3
"""
AWS Glue Manager for ETL operations and data transformation.
"""

import boto3
import json
import logging
from typing import List, Dict, Any, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class GlueManager:
    """AWS Glue Manager for ETL operations."""
    
    def __init__(self, region: str = 'us-east-1'):
        """Initialize GlueManager."""
        self.region = region
        self.glue_client = boto3.client('glue', region_name=region)
    
    def create_database(self, database_name: str, description: str = '') -> bool:
        """Create Glue database."""
        try:
            self.glue_client.create_database(
                DatabaseInput={'Name': database_name, 'Description': description}
            )
            logger.info(f"Created Glue database: {database_name}")
            return True
        except self.glue_client.exceptions.AlreadyExistsException:
            logger.info(f"Database {database_name} already exists")
            return True
        except Exception as e:
            logger.error(f"Error creating database: {str(e)}")
            return False
    
    def create_crawler(self, crawler_name: str, database_name: str,
                      s3_path: str, role_arn: str) -> bool:
        """Create Glue crawler for schema discovery."""
        try:
            self.glue_client.create_crawler(
                Name=crawler_name,
                Role=role_arn,
                DatabaseName=database_name,
                Description=f'Crawler for {s3_path}',
                Targets={'S3Targets': [{'Path': s3_path}]},
                SchemaChangePolicy={
                    'UpdateBehavior': 'UPDATE_IN_DATABASE',
                    'DeleteBehavior': 'LOG'
                }
            )
            logger.info(f"Created Glue crawler: {crawler_name}")
            return True
        except self.glue_client.exceptions.AlreadyExistsException:
            logger.info(f"Crawler {crawler_name} already exists")
            return True
        except Exception as e:
            logger.error(f"Error creating crawler: {str(e)}")
            return False
    
    def start_crawler(self, crawler_name: str) -> bool:
        """Start Glue crawler."""
        try:
            self.glue_client.start_crawler(Name=crawler_name)
            logger.info(f"Started crawler: {crawler_name}")
            return True
        except Exception as e:
            logger.error(f"Error starting crawler: {str(e)}")
            return False
    
    def get_crawler_status(self, crawler_name: str) -> Optional[str]:
        """Get crawler status."""
        try:
            response = self.glue_client.get_crawler(Name=crawler_name)
            status = response['Crawler'].get('State', 'UNKNOWN')
            logger.info(f"Crawler status: {status}")
            return status
        except Exception as e:
            logger.error(f"Error getting crawler status: {str(e)}")
            return None
    
    def create_job(self, job_name: str, script_location: str,
                   role_arn: str, job_config: Dict[str, Any]) -> bool:
        """Create Glue job for ETL."""
        try:
            self.glue_client.create_job(
                Name=job_name,
                Role=role_arn,
                Command={
                    'Name': 'glueetl',
                    'ScriptLocation': script_location
                },
                DefaultArguments=job_config.get('default_arguments', {}),
                ExecutionProperty={'MaxConcurrentRuns': 1},
                MaxRetries=1,
                Timeout=2880
            )
            logger.info(f"Created Glue job: {job_name}")
            return True
        except Exception as e:
            logger.error(f"Error creating job: {str(e)}")
            return False
    
    def start_job_run(self, job_name: str, arguments: Dict[str, str] = None) -> Optional[str]:
        """Start Glue job run."""
        try:
            response = self.glue_client.start_job_run(
                JobName=job_name,
                Arguments=arguments or {}
            )
            job_run_id = response['JobRunId']
            logger.info(f"Started job run: {job_run_id}")
            return job_run_id
        except Exception as e:
            logger.error(f"Error starting job run: {str(e)}")
            return None
    
    def get_job_run_status(self, job_name: str, run_id: str) -> Optional[str]:
        """Get Glue job run status."""
        try:
            response = self.glue_client.get_job_run(JobName=job_name, RunId=run_id)
            status = response['JobRun']['JobRunState']
            logger.info(f"Job run status: {status}")
            return status
        except Exception as e:
            logger.error(f"Error getting job run status: {str(e)}")
            return None
    
    def list_jobs(self) -> List[str]:
        """List all Glue jobs."""
        try:
            response = self.glue_client.list_jobs()
            jobs = response.get('JobNames', [])
            logger.info(f"Listed {len(jobs)} jobs")
            return jobs
        except Exception as e:
            logger.error(f"Error listing jobs: {str(e)}")
            return []


def main():
    """Main function for testing GlueManager."""
    gm = GlueManager()
    
    db_name = "analytics_db"
    if gm.create_database(db_name, "Analytics database"):
        jobs = gm.list_jobs()
        print(f"Jobs: {jobs}")


if __name__ == "__main__":
    main()
