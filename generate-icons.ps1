Add-Type -AssemblyName System.Drawing

$outDir = "$PSScriptRoot\resourcepack\assets\minecraft\textures\font\image\hud"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function Set-Pixel($bmp, $x, $y, $color) {
    if ($x -ge 0 -and $x -lt 16 -and $y -ge 0 -and $y -lt 16) {
        $bmp.SetPixel($x, $y, $color)
    }
}

function Fill-Rect($bmp, $x, $y, $w, $h, $color) {
    for ($dy = 0; $dy -lt $h; $dy++) {
        for ($dx = 0; $dx -lt $w; $dx++) {
            Set-Pixel $bmp ($x + $dx) ($y + $dy) $color
        }
    }
}

function Fill-Circle($bmp, $cx, $cy, $r, $color) {
    for ($dy = -$r; $dy -le $r; $dy++) {
        for ($dx = -$r; $dx -le $r; $dx++) {
            $dist = [Math]::Sqrt($dx * $dx + $dy * $dy)
            if ($dist -le $r) {
                Set-Pixel $bmp ($cx + $dx) ($cy + $dy) $color
            }
        }
    }
}

function Draw-Circle-Outline($bmp, $cx, $cy, $r, $color) {
    for ($dy = -$r; $dy -le $r; $dy++) {
        for ($dx = -$r; $dx -le $r; $dx++) {
            $dist = [Math]::Sqrt($dx * $dx + $dy * $dy)
            if ($dist -le $r -and $dist -ge ($r - 1)) {
                Set-Pixel $bmp ($cx + $dx) ($cy + $dy) $color
            }
        }
    }
}

# Colors
$transparent = [System.Drawing.Color]::FromArgb(0, 0, 0, 0)
$goldLight = [System.Drawing.Color]::FromArgb(254, 220, 130)
$gold = [System.Drawing.Color]::FromArgb(226, 196, 116)
$goldDark = [System.Drawing.Color]::FromArgb(198, 159, 53)
$outline = [System.Drawing.Color]::FromArgb(20, 15, 5)
$dial = [System.Drawing.Color]::FromArgb(245, 240, 230)
$hands = [System.Drawing.Color]::FromArgb(15, 10, 5)
$border = [System.Drawing.Color]::FromArgb(200, 200, 200)
$fill = [System.Drawing.Color]::FromArgb(58, 58, 58)
$redBright = [System.Drawing.Color]::FromArgb(225, 52, 52)
$redMain = [System.Drawing.Color]::FromArgb(182, 6, 6)
$redDark = [System.Drawing.Color]::FromArgb(119, 25, 25)
$white = [System.Drawing.Color]::FromArgb(255, 255, 255)
$rainBlue = [System.Drawing.Color]::FromArgb(100, 150, 220)

# === Clock icon ===
$bmp = New-Object System.Drawing.Bitmap(16, 16)
for ($i = 0; $i -lt 16; $i++) { for ($j = 0; $j -lt 16; $j++) { $bmp.SetPixel($i, $j, $transparent) } }
# Outer ring (gold)
Draw-Circle-Outline $bmp 8 8 7 $outline
Fill-Circle $bmp 8 8 6 $gold
Fill-Circle $bmp 8 8 6 $goldDark | Out-Null
# Gold gradient effect: lighter top-left, darker bottom-right
Fill-Circle $bmp 7 7 5 $goldLight
Fill-Circle $bmp 8 8 5 $gold
# Inner dial
Fill-Circle $bmp 8 8 4 $dial
# Hands: vertical pointing up + horizontal pointing right
Fill-Rect $bmp 7 4 2 4 $hands  # vertical hand (12 o'clock direction)
Fill-Rect $bmp 7 7 4 2 $hands  # horizontal hand (3 o'clock direction)
# Center dot
Fill-Rect $bmp 7 7 2 2 $hands
$path = Join-Path $outDir "clock.png"
$bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output "Saved: clock.png"

# === Location icon ===
$bmp = New-Object System.Drawing.Bitmap(16, 16)
for ($i = 0; $i -lt 16; $i++) { for ($j = 0; $j -lt 16; $j++) { $bmp.SetPixel($i, $j, $transparent) } }
# Rounded square badge with border
Fill-Rect $bmp 1 1 14 14 $border
Fill-Rect $bmp 2 2 12 12 $fill
# Red horizontal bar in center
Fill-Rect $bmp 3 7 10 3 $redDark
Fill-Rect $bmp 3 7 10 2 $redMain
Fill-Rect $bmp 4 7 8 1 $redBright
# Small highlight on red bar
Set-Pixel $bmp 5 7 $white
Set-Pixel $bmp 6 7 $white
$path = Join-Path $outDir "location.png"
$bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output "Saved: location.png"

# === Weather rain icon ===
$bmp = New-Object System.Drawing.Bitmap(16, 16)
for ($i = 0; $i -lt 16; $i++) { for ($j = 0; $j -lt 16; $j++) { $bmp.SetPixel($i, $j, $transparent) } }
# Cloud body - cluster of rounded rectangles
Fill-Rect $bmp 3 7 10 4 $white
Fill-Rect $bmp 5 5 5 3 $white
Fill-Rect $bmp 9 6 3 2 $white
Fill-Rect $bmp 4 8 8 3 $white
# Cloud outline (dark border around cloud shape)
# Top
Set-Pixel $bmp 5 4 $outline; Set-Pixel $bmp 6 4 $outline; Set-Pixel $bmp 7 4 $outline; Set-Pixel $bmp 8 4 $outline
Set-Pixel $bmp 9 5 $outline; Set-Pixel $bmp 10 5 $outline; Set-Pixel $bmp 11 5 $outline
Set-Pixel $bmp 12 6 $outline; Set-Pixel $bmp 13 6 $outline
# Right side
Set-Pixel $bmp 13 7 $outline; Set-Pixel $bmp 13 8 $outline; Set-Pixel $bmp 13 9 $outline; Set-Pixel $bmp 13 10 $outline
# Bottom
Set-Pixel $bmp 12 11 $outline; Set-Pixel $bmp 11 11 $outline; Set-Pixel $bmp 10 11 $outline
Set-Pixel $bmp 9 11 $outline; Set-Pixel $bmp 8 11 $outline; Set-Pixel $bmp 7 11 $outline
Set-Pixel $bmp 6 11 $outline; Set-Pixel $bmp 5 11 $outline; Set-Pixel $bmp 4 11 $outline
# Left side
Set-Pixel $bmp 3 10 $outline; Set-Pixel $bmp 3 9 $outline; Set-Pixel $bmp 3 8 $outline; Set-Pixel $bmp 3 7 $outline
Set-Pixel $bmp 4 6 $outline; Set-Pixel $bmp 4 5 $outline
# Rain drops
Fill-Rect $bmp 4 12 1 2 $rainBlue
Fill-Rect $bmp 7 13 1 2 $rainBlue
Fill-Rect $bmp 10 12 1 2 $rainBlue
$path = Join-Path $outDir "weather_rain.png"
$bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output "Saved: weather_rain.png"

Write-Output "All icons generated successfully."
