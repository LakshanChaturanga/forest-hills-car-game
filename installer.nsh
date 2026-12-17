; Forest Hills racing setup: music and welcome text
!macro customInit
  ${IfNot} ${Silent}
    InitPluginsDir
    File "/oname=$PLUGINSDIR\setup.wav" "${BUILD_RESOURCES_DIR}\setup.wav"
    ; play in the background and loop until setup closes
    System::Call 'winmm::PlaySound(t "$PLUGINSDIR\setup.wav", p 0, i 0x20009)'
  ${EndIf}
!macroend

!macro customWelcomePage
  !define MUI_WELCOMEPAGE_TITLE "Start your engines!"
  !define MUI_WELCOMEPAGE_TEXT "Forest Hills is rolling up to the start line.$\r$\n$\r$\nBroken bridges, city traffic and open valleys are waiting.$\r$\n$\r$\nClick Next to take your place on the grid."
  !insertmacro MUI_PAGE_WELCOME
!macroend
