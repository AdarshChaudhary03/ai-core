import json
import os
import boto3
from opensearchpy import OpenSearch, RequestsHttpConnection
from requests_aws4auth import AWS4Auth

OPENSEARCH_HOST = os.environ.get('OPENSEARCH_HOST', 'localhost')
INDEX_NAME = os.environ.get('INDEX_NAME', 'youtube-transcripts')

region = os.environ.get('AWS_REGION', 'us-east-1')
service = 'es'
credentials = boto3.Session().get_credentials()
awsauth = AWS4Auth(credentials.access_key, credentials.secret_key, region, service, session_token=credentials.token)

opensearch = OpenSearch(
    hosts=[{'host': OPENSEARCH_HOST, 'port': 443}],
    http_auth=awsauth,
    use_ssl=True,
    verify_certs=True,
    connection_class=RequestsHttpConnection
)

def lambda_handler(event, context):
    """
    Triggered by SQS Queue when a transcript file is deleted from S3.
    Deletes all vector embeddings associated with that video in OpenSearch.
    """
    deleted_count = 0
    for record in event.get('Records', []):
        sqs_body = json.loads(record['body'])
        if 'Records' not in sqs_body:
            continue
            
        for s3_record in sqs_body['Records']:
            object_key = s3_record['s3']['object']['key']
            
            # Delete all documents associated with s3_key
            query = {
                "query": {
                    "term": {
                        "s3_key.keyword": object_key
                    }
                }
            }
            res = opensearch.delete_by_query(index=INDEX_NAME, body=query)
            deleted_count += res.get('deleted', 0)
            
    return {
        "statusCode": 200,
        "body": json.dumps({"message": f"Successfully deleted {deleted_count} documents from OpenSearch."})
    }
