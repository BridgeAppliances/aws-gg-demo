# Notes on steps to run with commands 

## Provision Core Device  
### Flash pi fresh

Update and install java 
``` bash 
sudo apt update
sudo apt install default-jdk 
```

Make the necessary folders for the installer and certs
``` bash
mkdir ./GreengrassInstaller
sudo mkdir -p /greengrass/v2
```

### Download nucleus
Go to console & download connection kit

``` bash
scp {thing-name}-connectionKit.zip {user}@{hostname}.local:~
scp greengrass-nucleus-latest.zip {user}@{hostname}.local:~
```

### On the Pi

``` bash
unzip greengrass-nucleus-latest.zip -d ./GreengrassInstaller
sudo unzip {thing-name}-connectionKit.zip -d /greengrass/v2
sudo sed -i 's|{{config_dir}}|/greengrass/v2|g; s|{{nucleus_component}}|aws.greengrass.Nucleus|g' /greengrass/v2/config.yaml && sudo -E java -Droot="/greengrass/v2" -Dlog.store=FILE -jar ./GreengrassInstaller/lib/Greengrass.jar --init-config /greengrass/v2/config.yaml --component-default-user ggc_user:ggc_group --setup-system-service true
```

### Back in console  
It should show as healthy and registered


## Components
### Set up workspace
Install and config Greengrass Development Kit in a venv

*Requires AWS CLI to be installed*
``` bash
# create venv
python3 -m venv .venv

# activate (Mac/Linux)
source .venv/bin/activate

# verify you're using the venv python
which python3
python3 --version
```
Install the gdk 

``` bash
python3 -m pip install -U git+https://github.com/aws-greengrass/aws-greengrass-gdk-cli.git@v1.6.2
```

## UI Component
Configure the component. To start from scratch run and follow prompts
```bash 
gdk component init
``` 
Or create required files yourself
### Build and publish  
To build and publish the component based on the recipe and config file run 
``` bash 
gdk component build
gdk component publish 
```

### Add the S3 policy in console  
Create the following policy and attach it to the role the core device uses 

``` json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:GetBucketLocation"
            ],
            "Resource": [
                "arn:aws:s3:::{your parent s3 bucket made by gdk}",
                "arn:aws:s3:::{your parent s3 bucket made by gdk}/*"
            ]
        }
    ]
}
```


## API

Follow same steps to init, build, and publish. 

To build wheelhouse locally run the following
``` bash 
        rm -rf "./wheelhouse"
        mkdir -p "./wheelhouse"

        python -m pip download \
          -r "./requirements.txt" \
          -d "./wheelhouse" \
          --only-binary=:all: \
          --platform manylinux2014_aarch64 \
          --implementation cp \
          --python-version 313 \
          --abi cp313
```

## Deployment
In the console create a new deployment. Select the components that were just published and check they are usign the correct version and configuration. 

Select a target device or group. 

Deploy - wait for completion then your device has the new code!

### Going further
All the commands to build and publish can be run in a github action. Deployments can also be done in github actions for full CI/CD. 


