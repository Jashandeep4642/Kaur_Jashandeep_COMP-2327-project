
#define MyAppName "BankAccount Manager"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Yarrow-Mullein Bank - Jashandeep Kaur"
#define MyAppURL "https://www.yarrow-mullein.ca"
#define MyAppExeName "BankAccountManager.exe"

[Setup]
AppId={{A62D9F31-5E74-4B8C-9D21-8A43F7C61250}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
DefaultDirName={autopf}\BankAccount Manager
DefaultGroupName={#MyAppName}
UninstallDisplayIcon={app}\{#MyAppExeName}
PrivilegesRequired=admin
OutputDir=.
OutputBaseFilename=BankAccountManager-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
LicenseFile=EULA.txt
InfoBeforeFile=BeforeInstall.txt
InfoAfterFile=AfterInstall.txt

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; \
    GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "..\dist\BankAccountManager.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\BankAccount Manager"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\BankAccount Manager"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch BankAccount Manager"; \
    Flags: postinstall nowait skipifsilent
