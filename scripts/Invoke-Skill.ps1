<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-globalgap-export-readiness.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-globalgap-export-readiness'
)

$ErrorActionPreference = 'Stop'
$SkillId = '378'
$SkillSlug = 'agr-globalgap-export-readiness'
$RepoUrl = 'https://github.com/vbc-official/agr-globalgap-export-readiness.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin trang trại & GGN'; Detail = 'Diện tích, bản đồ GPS từng lô, số lượng lao động, mô hình đăng ký (Option 1 - đơn lẻ hoặc Option 2 - nhóm hộ) và thị trường xuất khẩu mục tiêu.' },
    @{ Field = 'Hồ sơ MRL & bảo vệ thực vật'; Detail = 'Danh mục hoạt chất thuốc BVTV đang dùng, lịch phun và kế hoạch lấy mẫu test đa dư lượng (Multi-residue analysis).' },
    @{ Field = 'Tài liệu đánh giá rủi ro'; Detail = 'Các bản đánh giá rủi ro hiện có về đất, nước, phân hữu cơ ủ hoai, sức khỏe an toàn lao động và vệ sinh sau thu hoạch.' },
    @{ Field = 'Hồ sơ nhân sự & đào tạo'; Detail = 'Hợp đồng lao động, bảng chấm công, hồ sơ tập huấn sử dụng thuốc, sơ cấp cứu và trang bị bảo hộ lao động (PPE).' }
)
$Checklist = @(
    'Bộ hồ sơ Đánh giá rủi ro (Risk Assessments) chuẩn GlobalG.A.P IFA v6',
    'Bảng kiểm tự đánh giá (Self-Assessment Checklist) phân loại Major Must và Minor Must',
    'Kế hoạch kiểm soát dư lượng (MRL) và biểu mẫu cân bằng khối lượng (Mass Balance)',
    'Danh mục chuẩn bị hiện trường nhà đóng gói, kho hóa chất và hồ sơ lao động GRASP'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Hoàn thiện tiêu chuẩn GlobalG.A.P phục vụ xuất khẩu nông sản'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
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
