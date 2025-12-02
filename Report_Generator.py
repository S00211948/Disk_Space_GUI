import pandas as pd
import os
import json
import sys

########################
# Input Output Functions
########################

def get_path():
# Get the path depending on file type
    if hasattr(sys, 'frozen'):  
        # When running as .exe
        return os.path.dirname(os.path.realpath(sys.executable))
    else:
        # When running as .py
        return os.path.dirname(os.path.realpath(__file__))

def read_config():
# Get the directory of the current file
    filepath = get_path()
    config_path = os.path.join(filepath,'config.json')
    with open(config_path,'r') as config:
        config = json.load(config)
    return config

##########################
# Report Builder Functions
##########################

def kb_to_gb(kb):
    return round(kb / (1024),2)

def build_report(devices, data):
    try:
        config = read_config()

        # Read the device CSV file
        df_data = pd.read_csv(data,header=0)
        df_data = df_data.dropna(subset=["Serial number"])

        # Read the IT CSV file
        df_devices = pd.read_excel(devices, header=0, sheet_name=config['Devices']['Sheet-Name'])

        # Read the Intune Data file
        df_output = df_data[df_data[config['Data']['Match-Column']].isin(df_devices[config['Devices']['Match-Column']])][config['Data']['Output-Columns']].copy()

        df_output['Free storage'] = df_output['Free storage'].apply(kb_to_gb)

        df_output.sort_values('Free storage',ascending=True,inplace=True)

        # Map 'Location' values based on 'Device Name' matching 'New PC Name'
        device_to_location = df_devices.set_index('New PC Name')['Location'].to_dict()
        df_output['Location'] = df_output['Device name'].map(device_to_location)

        os.makedirs(config['Output-Location'], exist_ok=True)
        df_output.to_csv(f'{config["Output-Location"]}/DiskSpaceReport.csv', index=False)
        return {'Success':True,'Message':f'{config["Output-Location"]}DiskSpaceReport.csv'}

    except Exception as e:
        print(e)
        return {'Success':False,'Message':e}