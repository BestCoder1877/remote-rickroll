# Remote Rickroll

## Overview
Remote Rickroll is an app built with Flask (that is also avalible as an exe) that allows you to Rickroll someone remotely over a local network.
#

## How to download
To download this app go to the [releases page](https://github.com/BestCoder1877/remote-rickroll/releases) and download Remote Rickroll.exe . 
#

## How to run on startup
If you want to be able to rickroll the victim after the computer restarts put the Remote Rickroll exe in the startup folder. To get to the startup folder press Win+R and type shell:startup then press enter. After moving the file to the startup folder remember to run the exe.
#

## How to trigger the rickroll
To find out how to trigger the rickroll download and run Get Url.exe from the [releases page](https://github.com/BestCoder1877/remote-rickroll/releases). After you know how to trigger the rickroll you can optionally delete Get Url.exe. Keep in mind that you have to be on the same wifi network as the victim for Remote Rickroll to work. Remote Rickroll sometimes will not work if it is remotely triggered by an iPhone.
#

## How to build from source (Advanced Users Only)
> [!WARNING]
> Building from source is completely optional and is only something advanced users should do.

To build from source make sure you have python and git installed. Then run the commands below.
```
git clone https://github.com/BestCoder1877/remote-rickroll.git
cd remote-rickroll
pip install -r requirements.txt
pyinstaller --onefile --noconsole main.py --name "Remote Rickroll" --icon "rick-roll.ico"
cd url
pyinstaller --onefile --noconsole main.py --name "Get Url" --icon "../rick-roll.ico"
```
#

## Icon Credits
Icons made by [The iconfactory](https://www.shareicon.net/author/the-iconfactory) on [shareicon.net](https://www.shareicon.net/)