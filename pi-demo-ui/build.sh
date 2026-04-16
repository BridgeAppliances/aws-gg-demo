if [ $# -ne 2 ]; then
  echo 1>&2 "Usage: $0 COMPONENT-NAME COMPONENT-VERSION"
  exit 3
fi

COMPONENT_NAME=$1
VERSION=$2

echo "Building component: $COMPONENT_NAME, version: $VERSION"

# copy recipe to greengrass-build
cp recipe.yaml ./greengrass-build/recipes

# create custom build directory
#rm -rf ./custom-build
#mkdir -p ./custom-build/$COMPONENT_NAME
echo "Installing dependencies..."
npm install
echo "Running build..."
npm run build
echo "Zipping build directory..."
rm -f build.zip
zip -r build.zip dist
#mkdir -p ./custom-build/$COMPONENT_NAME
mkdir -p ./greengrass-build/artifacts/$COMPONENT_NAME/$VERSION/
# copy archive to greengrass-build
cp ./build.zip ./greengrass-build/artifacts/$COMPONENT_NAME/$VERSION/

# zip up archive
#cp ./build.zip  ./custom-build/$COMPONENT_NAME

