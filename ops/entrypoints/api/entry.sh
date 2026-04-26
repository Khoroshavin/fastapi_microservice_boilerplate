#!/bin/sh

if [ "$IS_DEVELOPMENT" ] && [ "$IS_DEVELOPMENT" = "1" ]; then
  . /ops/entrypoints/api/environments/development.sh

elif [ "$IS_STAGING" ] && [ "$IS_STAGING" = "1" ]; then
  . /ops/entrypoints/api/environments/staging.sh

elif [ "$IS_PRODUCTION" ] && [ "$IS_PRODUCTION" = "1" ]; then
  . /ops/entrypoints/api/environments/production.sh

else
  . /ops/entrypoints/api/environments/production.sh
fi
