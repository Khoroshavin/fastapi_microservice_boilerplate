#!/bin/sh

if [ "$IS_DEVELOPMENT" ] && [ "$IS_DEVELOPMENT" = "1" ]; then
  . /ops/entrypoints/admin/environments/development.sh

elif [ "$IS_STAGING" ] && [ "$IS_STAGING" = "1" ]; then
  . /ops/entrypoints/admin/environments/staging.sh

elif [ "$IS_PRODUCTION" ] && [ "$IS_PRODUCTION" = "1" ]; then
  . /ops/entrypoints/admin/environments/production.sh

else
  . /ops/entrypoints/admin/environments/production.sh
fi
