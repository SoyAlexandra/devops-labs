#!/bin/bash

echo "What is your name?"
read name

echo "How old are you?"
read age

# age must be a number
if ! [[ "$age" =~ ^[0-9]+$ ]]; then
    echo "Error: you must enter a number"
    exit 1
fi



echo "Hola $name, you are $age years old and you are rich"



