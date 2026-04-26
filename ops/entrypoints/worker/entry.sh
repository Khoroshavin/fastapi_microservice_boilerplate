#!/bin/sh

if [ "$IS_DEVELOPMENT" ] && [ "$IS_DEVELOPMENT" = "1" ]; then
  . /ops/entrypoints/worker/environments/development.sh

elif [ "$IS_STAGING" ] && [ "$IS_STAGING" = "1" ]; then
  . /ops/entrypoints/worker/environments/staging.sh

elif [ "$IS_PRODUCTION" ] && [ "$IS_PRODUCTION" = "1" ]; then
  . /ops/entrypoints/worker/environments/production.sh

else
  . /ops/entrypoints/worker/environments/production.sh
fi
