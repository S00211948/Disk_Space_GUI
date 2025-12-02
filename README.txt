How to use report generator
===========================
NOTE: You must have the config.json in the same folder as the application

Select a data source, this should be an exported csv from intune of windows devices with the "Serial number","Free storage","Device name" columns included

Select a device list, this should be a downloaded copy of the IT Equipment Tracker excel workbook

Click generate, the file should be saved to "C:/Reports/"

The script will find all of the devices from the device list in the data list if they exist and sort them by free storage.
If any of the required columns are missing it will fail.

# Additonal Info

The column names, which column to match based on, the output file location, and which columns to include in the output file can be updated in the config.json