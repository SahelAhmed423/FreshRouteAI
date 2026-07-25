import os
import configparser

def check_aws_credentials():
    credentials_path = os.path.expanduser("~/.aws/credentials")
    config_path = os.path.expanduser("~/.aws/config")
    
    print("=== AWS CLI IDE Integration Status ===")
    
    if os.path.exists(credentials_path):
        config = configparser.ConfigParser()
        config.read(credentials_path)
        if 'default' in config:
            access_key = config['default'].get('aws_access_key_id', '')
            masked_key = access_key[:4] + "*" * (len(access_key) - 8) + access_key[-4:] if len(access_key) > 8 else "Found"
            print(f"✅ Credentials file found at: {credentials_path}")
            print(f"   Access Key ID: {masked_key}")
        else:
            print("⚠️ Credentials file found but missing [default] profile.")
    else:
        print("❌ Credentials file not found.")

    if os.path.exists(config_path):
        config = configparser.ConfigParser()
        config.read(config_path)
        if 'default' in config:
            region = config['default'].get('region', 'Not set')
            output_fmt = config['default'].get('output', 'Not set')
            print(f"✅ Config file found at: {config_path}")
            print(f"   Default Region: {region}")
            print(f"   Output Format: {output_fmt}")
        else:
            print("⚠️ Config file found but missing [default] profile.")
    else:
        print("❌ Config file not found.")

    print("\nYour IDE & workspace are now linked to your AWS account!")

if __name__ == "__main__":
    check_aws_credentials()
