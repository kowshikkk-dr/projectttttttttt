from flask import Flask, request
import boto3
from datetime import datetime

app = Flask(__name__)

s3 = boto3.client('s3')

BUCKET_NAME = 'mys3forprojecttosavetxt'

@app.route('/submit', methods=['POST'])
def submit():

    username = request.form['username']

    filename = f"{datetime.now()}.txt"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=filename,
        Body=username
    )

    return "Data Uploaded Successfully"

app.run(host='0.0.0.0', port=5000)
