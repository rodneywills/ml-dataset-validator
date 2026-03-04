# ML Dataset Validator

Simple Python tool for validating dataset structure before machine learning training.

## Features

- Checks dataset shape
- Displays column names
- Detects missing values
- Helps identify data issues before training models

## Requirements

Install dependencies:

pip install -r requirements.txt

## Usage

Run the validator on a dataset:

python validator.py dataset.csv

## Example Output

Dataset shape: (1000, 12)

Columns:
- age
- salary
- department
- experience

Missing values per column:
age: 0
salary: 3
department: 0
experience: 1

## Purpose

This project demonstrates basic dataset validation techniques commonly used in machine learning pipelines.
