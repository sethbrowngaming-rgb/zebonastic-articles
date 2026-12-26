# Transcribes a 16 kHz mono WAV with the recognizer built into Windows. Usage: check-speech.ps1 <file.wav>
param($f)
Add-Type -AssemblyName System.Speech
$r=New-Object System.Speech.Recognition.SpeechRecognitionEngine
$r.LoadGrammar((New-Object System.Speech.Recognition.DictationGrammar)); $r.SetInputToWaveFile($f)
$o=@(); for($i=0;$i -lt 60;$i++){ try{ $x=$r.Recognize() }catch{ break }; if($x -ne $null){ $o+=$x.Text } }; $o -join " / "
