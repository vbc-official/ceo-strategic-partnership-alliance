<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-strategic-partnership-alliance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-strategic-partnership-alliance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '496'
$SkillSlug = 'ceo-strategic-partnership-alliance'
$RepoUrl = 'https://github.com/vbc-official/ceo-strategic-partnership-alliance.git'

$RequiredInputs = @(
    @{ Field = 'Mục tiêu hợp tác & Giá trị đóng góp mỗi bên'; Detail = 'Mỗi bên mang lại tài sản gì (khách hàng, công nghệ, thương hiệu, vốn, giấy phép, kênh bán).' },
    @{ Field = 'Thông tin & Vị thế đối tác'; Detail = 'Quy mô đối tác, văn hóa ra quyết định và người bảo trợ nội bộ (Executive Sponsor) bên phía đối tác.' },
    @{ Field = 'Mô hình kinh tế dự kiến'; Detail = 'Cơ chế chia sẻ doanh thu (Revenue Share), hoa hồng giới thiệu (Referral Fee) hay góp vốn liên doanh.' },
    @{ Field = 'Rủi ro lộ bí mật & Tranh chấp khách hàng'; Detail = 'Khả năng đối tác sao chép sản phẩm hoặc giành quyền sở hữu khách hàng sau khi hợp tác.' }
)
$Checklist = @(
    'Bảng phân tích Giá trị trao đổi (Value Exchange Canvas) và Thẩm định đối tác.',
    'Khung điều khoản hợp tác (Partnership Term Sheet) gồm KPI, Chia sẻ doanh thu, SHTT và Exit.',
    'Kế hoạch triển khai Pilot 90 ngày kèm đầu mối điều phối hai bên.',
    'Checklist các điều khoản bảo vệ trước khi chuyển luật sư soạn Hợp đồng chính thức.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế cấu trúc hợp tác chiến lược và liên minh cùng có lợi'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
