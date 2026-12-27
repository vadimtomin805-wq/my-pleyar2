#define MyAppName "MP3 Player"
#define MyAppVersion "0.1.0"
#define MyAppExeName "MP3Player.exe"
[Setup]
AppId={{7B8C0F10-4D56-4B2C-AF45-0D53E8D17A99}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
DefaultDirName={localappdata}\Programs\MP3 Player
DefaultGroupName={#MyAppName}
OutputDir=Output
OutputBaseFilename=setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
LicenseFile=LICENSE.txt
[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"
[Tasks]
Name: "desktopicon"; Description: "Создать ярлык на рабочем столе"; Flags: unchecked
[Files]
Source: "dist\MP3Player.exe"; DestDir: "{app}"; Flags: ignoreversion
[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon
[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Запустить MP3 Player"; Flags: nowait postinstall skipifsilent
