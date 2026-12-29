; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{1B3DBF33-F7F6-5CCA-9926-56048BCB9312}
AppName=LED Crazy Eights
AppVersion={#AppVersion}
AppVerName=LED Crazy Eights {#AppVersion}
DefaultDirName={autopf}\LED Crazy Eights
DefaultGroupName=LED Crazy Eights
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDCrazyEightsSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDCrazyEights.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDCrazyEights\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Crazy Eights"; Filename: "{app}\LEDCrazyEights.exe"
Name: "{autodesktop}\LED Crazy Eights"; Filename: "{app}\LEDCrazyEights.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDCrazyEights.exe"; Description: "&Play LED Crazy Eights now"; Flags: nowait postinstall skipifsilent
