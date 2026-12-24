$ErrorActionPreference = "Stop"
$root = "c:\Users\HP\Downloads\SANF Study Case\07_Presentation"
$pptxPath = Join-Path $root "Final_Presentation.pptx"
$pdfPath  = Join-Path $root "Final_Presentation.pdf"
$pngDir   = Join-Path $root "slide_previews"

if (!(Test-Path $pngDir)) {
    New-Item -ItemType Directory -Path $pngDir | Out-Null
}

$ppt = New-Object -ComObject PowerPoint.Application
try {
    # Open presentation without window focus requirement (WithWindow = msoFalse = 0)
    $pres = $ppt.Presentations.Open($pptxPath, -1, 0, 0)
    # ppSaveAsPDF = 32
    $pres.SaveAs($pdfPath, 32)
    Write-Host "[OK] Exported PDF preview: $pdfPath"

    $idx = 1
    foreach ($slide in $pres.Slides) {
        $outPng = Join-Path $pngDir ("Slide_{0:D2}.png" -f $idx)
        $slide.Export($outPng, "PNG", 1920, 1080)
        Write-Host "[OK] Exported PNG preview: $outPng"
        $idx++
    }
    $pres.Close()
}
finally {
    $ppt.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt) | Out-Null
}
