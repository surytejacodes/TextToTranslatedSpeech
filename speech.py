import boto3

polly = boto3.client('polly', region_name='us-east-1')

def text_to_speech(text, voice_id, filename='output.mp3'):
    response = polly.synthesize_speech(
        Text=text,
        OutputFormat='mp3',
        VoiceId=voice_id
    )
    with open(filename, 'wb') as f:
        f.write(response['AudioStream'].read())
    return filename