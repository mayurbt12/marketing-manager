#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
mv marketing/_private marketing/private
printf '*\n' > marketing/private/.gitignore
