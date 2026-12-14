// Explicit lexical facet definitions for routing, not semantic deduplication.
module.exports=[
  {
    "facet": "dualboot",
    "pattern": "\\bdual[\\s-]*boot\\b|separate (?:ssd|drives?|computers?|machines?)|second (?:ssd|drive|nvme)|bootloader|\\bGRUB\\b",
    "flags": "i"
  },
  {
    "facet": "virtual-machines",
    "pattern": "\\bVMs?\\b|virtuali[sz]|virtual machines?|\\bKVM\\b|\\bQEMU\\b|\\bVFIO\\b|Hyper[\\s-]*V|VirtualBox|VMware|WinApps|Winboat|WSL2?",
    "flags": "i"
  },
  {
    "facet": "gpu-passthrough",
    "pattern": "\\bVFIO\\b|GPU passthrough|PCIe assignment|IOMMU|SR-IOV|GPU virtuali[sz]|dedicated GPU|dedicated video card",
    "flags": "i"
  },
  {
    "facet": "shared-filesystems",
    "pattern": "\\bNTFS\\b|exFAT|ext4|btrfs|shared data drives?|shared storage|Fast Startup|fast restart|hibernating shutdown",
    "flags": "i"
  },
  {
    "facet": "windows-return",
    "pattern": "return(?:ed|ing)? to (?:Win|Windows)|revert|reinstall(?:ed|ation)? Windows|migration fallback|switch(?:ed)? back|back to Windows",
    "flags": "i"
  },
  {
    "facet": "cad",
    "pattern": "\\bCAD\\b|\\bCAM\\b|AutoCAD|SolidWorks|Solidus|Fusion\\s?360|FreeCAD|BricsCAD|SketchUp|Onshape|Revit|Archicad|CATIA|Creo|SolveSpace|OpenSCAD|DWG|BIM|OpenRoads|MicroStation",
    "flags": "i"
  },
  {
    "facet": "adobe",
    "pattern": "\\bAdobe\\b|Photoshop|Illustrator|InDesign|Lightroom|Premiere|After Effects|\\bAnimate\\b|AdobeWine|Creative Cloud",
    "flags": "i"
  },
  {
    "facet": "image-video",
    "pattern": "GIMP|Krita|Inkscape|DaVinci|Resolve|Kdenlive|Blender|darktable|Photopea|Clip Studio|video edit|Affinity",
    "flags": "i"
  },
  {
    "facet": "compatibility-layers",
    "pattern": "\\bWine\\b|WineHQ|CrossOver|Bottles|Lutris|Winetricks|compatibility layer",
    "flags": "i"
  },
  {
    "facet": "msoffice",
    "pattern": "MS\\s?Office|Microsoft 365|MS365|Office 365|LibreOffice|OnlyOffice|Outlook|\\bExcel\\b|PowerPoint|Microsoft Word|Teams\\b",
    "flags": "i"
  },
  {
    "facet": "cloud-sync",
    "pattern": "OneDrive|SharePoint|rclone|Insync|Syncthing|kDrive|Google Drive|Nextcloud|cloud sync|selective sync|Files On.Demand",
    "flags": "i"
  },
  {
    "facet": "work-it",
    "pattern": "corporate|employer|enterprise|vendor support|managed (?:PC|work|device)|domain join|Active Directory|Entra|Azure|\\bVPN\\b",
    "flags": "i"
  },
  {
    "facet": "daw",
    "pattern": "\\bDAWs?\\b|Ableton|FL Studio|Bitwig|Reaper|Ardour|Cubase|Logic Pro|Studio One|Pro Tools|Synkopa",
    "flags": "i"
  },
  {
    "facet": "audio-plugins",
    "pattern": "\\bVST[23]?\\b|\\bLV2\\b|\\bCLAP\\b|audio plugins?|yabridge|Kontakt|Native Instruments|iLok|AmpliTube|Waves|Melodyne|virtual instruments?",
    "flags": "i"
  },
  {
    "facet": "audio-stack",
    "pattern": "PipeWire|PulseAudio|\\bJACK\\b|\\bALSA\\b|ASIO|WirePlumber|audio stack|real.time audio|audio server",
    "flags": "i"
  },
  {
    "facet": "audio-interfaces",
    "pattern": "audio interfaces?|Focusrite|Scarlett|MOTU|Behringer|Audient|RME|UAD|Universal Audio|PreSonus|class.compliant|microphone|headset|\\bDAC\\b",
    "flags": "i"
  },
  {
    "facet": "latency",
    "pattern": "latency|buffer size|xruns?|dropouts?|real.time|low.latency|crackl",
    "flags": "i"
  },
  {
    "facet": "fingerprint",
    "pattern": "fingerprint|libfprint|fprintd|biometric|Goodix|Synaptics|Chipsailing|YubiKey Bio",
    "flags": "i"
  },
  {
    "facet": "authentication",
    "pattern": "\\bPAM\\b|polkit|FIDO2|YubiKey|Howdy|password manager|login policy|screen unlock",
    "flags": "i"
  },
  {
    "facet": "docking",
    "pattern": "dock(?:ing)?\\b|DisplayLink|Thunderbolt|USB.C hub|USB.C/TB|KVM switch|HP ZBook",
    "flags": "i"
  },
  {
    "facet": "battery",
    "pattern": "batter(?:y|ies)|runtime|charge control|charge threshold|battery life|capacity|cycle count",
    "flags": "i"
  },
  {
    "facet": "suspend",
    "pattern": "suspend|hibernat|standby|sleep mode|wake in bag|resume|s2idle|S0ix|S3 sleep|modern standby",
    "flags": "i"
  },
  {
    "facet": "power-tuning",
    "pattern": "powertop|\\bTLP\\b|TuneD|power.profiles|power saver|power tun|power management|asusctl|auto.cpu.freq|undervolt|energy consumption",
    "flags": "i"
  },
  {
    "facet": "nvidia",
    "pattern": "NVIDIA|GeForce|RTX\\s?\\d{3,4}|GTX\\s?\\d{3,4}|nouveau|NVK",
    "flags": "i"
  },
  {
    "facet": "amd",
    "pattern": "\\bAMD\\b|Radeon|Ryzen|AMDGPU|RX\\s?\\d{3,4}|ROCm",
    "flags": "i"
  },
  {
    "facet": "intel",
    "pattern": "\\bIntel\\b|Intel Arc|i915|Meteor Lake|Panther Lake|Wildcat",
    "flags": "i"
  },
  {
    "facet": "hybrid-graphics",
    "pattern": "dGPU|iGPU|Optimus|hybrid graphics|switchable graphics|prime render",
    "flags": "i"
  },
  {
    "facet": "display",
    "pattern": "fractional scaling|scaling|HiDPI|adaptive sync|VRR|G.Sync|FreeSync|multi.monitor|external display|resolution|refresh rate|HDR|4K",
    "flags": "i"
  },
  {
    "facet": "wayland-x11",
    "pattern": "Wayland|XWayland|\\bX11\\b|\\bXorg\\b|display server|Sway|Hyprland|Niri",
    "flags": "i"
  },
  {
    "facet": "wireless",
    "pattern": "Wi[\\s-]?Fi|Bluetooth|wireless network|wireless driver|wireless card",
    "flags": "i"
  },
  {
    "facet": "storage",
    "pattern": "\\bSSD\\b|\\bNVMe\\b|\\bHDD\\b|disk failure|filesystem|partitions?|SMART|TRIM",
    "flags": "i"
  },
  {
    "facet": "anticheat",
    "pattern": "anti[\\s-]?cheat|\\bEAC\\b|Easy Anti.Cheat|BattlEye|Vanguard|Ricochet|kernel AC|kernel anticheat",
    "flags": "i"
  },
  {
    "facet": "eac",
    "pattern": "\\bEAC\\b|Easy Anti.Cheat",
    "flags": "i"
  },
  {
    "facet": "battleye",
    "pattern": "BattlEye",
    "flags": "i"
  },
  {
    "facet": "kernel-ac",
    "pattern": "kernel.level anti|kernel anti|kernel AC|kernel.mode anti|rootkit|eBPF anti",
    "flags": "i"
  },
  {
    "facet": "proton",
    "pattern": "\\bProton\\b|ProtonDB|GE.Proton|Steam Play|SteamOS|Steam Deck",
    "flags": "i"
  },
  {
    "facet": "gaming-perf",
    "pattern": "\\bFPS\\b|frame rate|frametime|gaming performance|shader|stutter|DirectX|DX12|Vulkan|benchmark",
    "flags": "i"
  },
  {
    "facet": "competitive-games",
    "pattern": "Valorant|Fortnite|Call of Duty|\\bCOD\\b|Battlefield|Overwatch|GTA|For Honor|League of Legends|\\bLoL\\b|Rocket League|multiplayer|competitive gaming",
    "flags": "i"
  },
  {
    "facet": "secure-boot",
    "pattern": "Secure Boot|kernel sign|module sign|signed kernel|signature|trusted keys",
    "flags": "i"
  },
  {
    "facet": "rolling-release",
    "pattern": "rolling release|rolling distro|bleeding.edge|\\bArch\\b|CachyOS|EndeavourOS|Tumbleweed|Manjaro",
    "flags": "i"
  },
  {
    "facet": "stable-release",
    "pattern": "\\bLTS\\b|Debian stable|Ubuntu LTS|stable release|point release|release cycle|long.term support",
    "flags": "i"
  },
  {
    "facet": "update-breakage",
    "pattern": "update.{0,30}(?:break|fail|crash|regress)|(?:break|fail|crash|regress).{0,30}update|kernel panic|rollback|snapshot|package manager",
    "flags": "i"
  },
  {
    "facet": "security-patches",
    "pattern": "security update|security patch|kernel EOL|CVE|vulnerabilit|vendor patch|upstream support",
    "flags": "i"
  },
  {
    "facet": "windows-updates",
    "pattern": "Windows Update|Win(?:dows)?\\s?11.{0,50}update|Win(?:dows)?\\s?10.{0,50}update|forced update",
    "flags": "i"
  },
  {
    "facet": "distro-choice",
    "pattern": "\\bMint\\b|\\bFedora\\b|\\bUbuntu\\b|\\bDebian\\b|\\bArch\\b|CachyOS|Bazzite|Nobara|openSUSE|NixOS|Deepin|Solus",
    "flags": "i"
  },
  {
    "facet": "desktop-env",
    "pattern": "\\bKDE\\b|Plasma|\\bGNOME\\b|Cinnamon|XFCE|MATE|LXQt|COSMIC|desktop environment",
    "flags": "i"
  },
  {
    "facet": "installation",
    "pattern": "installer|installation media|install(?:ed|ation)? Linux|bootable USB|partitioning|dual[\\s-]*boot|boot failure",
    "flags": "i"
  },
  {
    "facet": "backup",
    "pattern": "backup|back up|restore|recovery|data loss|cloud Trash|snapshot",
    "flags": "i"
  },
  {
    "facet": "accessibility",
    "pattern": "assistive|accessibility|screen reader|speech recognition|touch keyboard|touchscreen|stylus|pen input",
    "flags": "i"
  },
  {
    "facet": "privacy",
    "pattern": "privacy|telemetry|tracking|data sovereignty|surveillance|Copilot",
    "flags": "i"
  },
  {
    "facet": "ai-software",
    "pattern": "AI[- ](?:assist|generat|develop|writ|built|coding)|vibe.cod|AI tools?|AI agent|AI features?|Copilot|ChatGPT",
    "flags": "i"
  }
];
