PyTest

docker run -i --rm \
    -v ~/.aws:/home/hadoop/.aws \
    -v $WORKSPACE_LOCATION:/home/hadoop/workspace/ \
    --workdir /home/hadoop/workspace \
    -e AWS_PROFILE=$PROFILE_NAME \
    --name glue5_pytest \
    public.ecr.aws/glue/aws-glue-libs:5 \
    -c "python3.11 -m pytest --disable-warnings"

Key Differences from Glue 4.0

    Single container image for both batch and streaming jobs
    Default user is hadoop (previously glue_user)
    JupyterLab and Livy has been removed (can be manually installed)
    Open table format libraries (Iceberg, Hudi, Delta) pre-loaded by default
