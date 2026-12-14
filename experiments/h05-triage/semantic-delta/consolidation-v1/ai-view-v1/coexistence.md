# coexistence
Candidate thematic view. U lines = full scoped claims; X lines = cross-theme references. R=corrected row IDs; resolve original evidence via row-evidence.json. Do not equate reported claims with verified facts. Uninspected media remain unresolved.

## Choice of host, guest and application workflow
U coexistence/CO001 | R=P003:25,P005:17,P009:33 | VM/dualboot/separate machines are alternatives when required Windows software has no satisfactory native or compatibility-layer path; VM needs resources; one work/personal separate-computer user has 20y experience. Vendor/employer support and coworker interoperability may rule out even a VM. Dec2025 commenter claims AutoCAD/SolidWorks lack acceptable Linux-native/layer options; alleged deliberate Autodesk/Revit anti-Linux checks unverified; alternatives vary in feature/quality.
U coexistence/CO002 | R=P003:25 | Hybrid VM cases: one configured GPU passthrough for partner's multiplayer gaming, Windows development and music tools judged below AmpliTube level on Linux; another uses 2 GPUs and multi-input monitors for CAD/Photoshop switching, dislikes GIMP.
U coexistence/CO003 | R=P003:31 | KVM/QEMU VFIO AutoCAD feels bare-metal to a user with sufficient CPU/RAM, dedicated GPU and USB controller; project scale unanswered. Separate VDI builder served hundreds of Autodesk users; zero-lag large-plan/complex-building production question unanswered.
X coexistence/CO004 | R=P005:19 | -> creative/CR019, creative/CR020
X coexistence/CO005 | R=P005:20 | -> creative/CR053
X coexistence/CO006 | R=P009:32 | -> creative/CR158
X coexistence/CO007 | R=P009:33 | -> creative/CR084
X coexistence/CO008 | R=P009:35 | -> creative/CR084
X coexistence/CO009 | R=P009:34 | -> creative/CR204

## VFIO capabilities and limitations
U coexistence/CO010 | R=P003:26 | ArchWiki VFIO attempt complicated; author explains PCIe assignment to vfio-pci, libvirt/virt-manager selection (may bind automatically), QEMU guest sees host PCIe device; enterprise SR-IOV can expose virtual replicas (2/4/6/8/10/12/16 cited), e.g. NIC/storage/enterprise GPU for VPS.
U coexistence/CO011 | R=P003:27 | IOMMU grouping: enterprise often finer than desktops/laptops; sharing group can require assigning extra devices and losing host access. ACS patch apparent isolation risks shared-group security/VM escape; author says unsuitable for enterprise, home acceptability opinion only.
U coexistence/CO012 | R=P003:28 | Device reset: many PCIe devices rebind to host without reboot; cheap USB controllers/specific devices may fail, AMD GPU reset/reinit limitations and vendor-reset partial coverage; author says NVIDIA consumer GPU ROM may be truncated/scrambled after host boot, matching VBIOS may be needed.
U coexistence/CO013 | R=P003:29 | Display: rebind may require display-server restart/reconfiguration, single GPU requires releasing host display/EFI framebuffer; EFI text console may not recover, SSH debugging/reboot; ipaqmaster/vfio automation project, maintenance reduced due gaming limits.
U coexistence/CO014 | R=P003:30 | Gaming: kernel AC can block VMs, bypass attempts risk permanent bans; blanket other-games-work claim disputed by noncompetitive Linux failures. VFIO still useful for Windows-only software failing Wine, e.g. AutoCAD.

## Dual boot and migration fallback
U coexistence/CO015 | R=P005:18,P045:28,P045:30 | Separate drives preferred by several commenters to avoid Windows-after-Linux boot-record overwrite; Windows-first easier claim not guarantee. Same-drive risk reported, not universal.
U coexistence/CO016 | R=P045:28 | Ubuntu workstation Jan2026: veteran Linux server user wants fresh Ubuntu NVMe and existing Windows NVMe in second slot, BIOS Ubuntu default due forced AI; advice disconnect Windows during install/reconnect then BIOS/GRUB selection; gradual replacement FreeCAD/Fusion360, darktable/Lightroom, Steam Proton; old MBR/jumper/driver issues said easier now.
X coexistence/CO017 | R=P005:18 | -> creative/CR203
U coexistence/CO018 | R=P045:30 | Secure Boot may need disabling/re-enabling per guide, Fast Startup disable; GRUB can detect/add Windows SSD with Linux boot priority and visible menu; setup-specific advice.
U coexistence/CO019 | R=P045:31 | Dualboot outcomes: legacy XP+LXLE14.04 dualdrive once MX third, later Linux moved to separate PCs; another used Windows/Linux at work since1996; another unused Windows NVMe months, poor Windows after offline months, reclaimed for Linux.
U coexistence/CO020 | R=P045:32 | Bazzite ujust enable-virtualization suggested; ROG Ally user objects console focus/immutable FS for workstation, critic claims OP didn't mention gaming though reply mentioned Steam/Proton; Big Picture not necessary; Windows VM retains AI concern.
U coexistence/CO021 | R=P024:24 | Cinnamon NVIDIA driver criticism, KDE/classic GNOME and same-drive dualboot suggestion; missing parent, unverified.
U coexistence/CO022 | R=P049:22 | Windows reinstall May2026: missing root context, quoted inability to return due USB install issue; suspected bad USB, reflash ISO on different USB/Windows PC/library, Linux reflashing unspecified, VirtualBox Windows Media Creation Tool reportedly works; alleged Windows reading newly written USB corrupts it, earlier drive detection failure, need errors; no diagnosis.
U coexistence/CO023 | R=P049:23 | Fallback: Mint old laptop liked not main OS, accidental Windows deletion on first install followed by 2y Fedora daily, compare fix complexity/preserve return path; Bazzite confusion unspecified, CachyOS alternative 80d trouble-free report.

## Shared disks and filesystems
U coexistence/CO024 | R=P026:44,P026:45,P045:29,P045:30 | NTFS shared storage: fully shut down Windows, disable Fast Startup/hibernating shutdown, Windows NTFS repair suggested; disconnect data drives for install where possible and back up valued files. Jan2026 OP uses Synology NAS, plans TrueNAS.
U coexistence/CO025 | R=P026:44 | Mint22.3 case: Kingston SA400S37480G SBFKKB.3 SSD formatted for Mint; WDC WD5000LPCX-24C6HT0 02.01A02 backup HDD NTFS preserved. Initially root-owned RO, ownership change insufficient; rw mount reported unclean fs/Windows cached metadata, unsafe state RO fallback; OP says ntfsprogs + ntfsfix -b -d /dev/sdb1 fixed it (sudo apt install ntfsprogs cited, case-specific not general instruction).
U coexistence/CO026 | R=P026:45 | Other NTFS opinions/advice: migrate to ext4/btrfs, exFAT for shared data, Mint slow to receive kernel NTFS improvements, NTFS painful.

## Hybrid-use cases and reversals
U coexistence/CO027 | R=P024:25 | Jun2026 reports: Windows since95 repeated Win11 fresh-install problems gone Linux, dualboot gaming only; another gaming issues persist but avoids reverting. Separate Linux+Windows26y since1996/DOS user appreciates terminal, Windows driver interference/late work updates, Linux primary; Win10 announcement2015 triggered prior return to Windows as stated, reinstalled Linux at Win11 announcement and preference improved.
U coexistence/CO028 | R=P024:26 | Fedora KDE: user dislikes two work Win11 laptops, main Fedora for most work, Windows still better some tasks; Copilot hardware key, Edge pressure, fixed taskbar/external customization, scattered settings, OS-breaking updates and telemetry freezes alleged; corporate Teams/Outlook/Office/Azure convenience, competitive games/specialized apps exceptions; Mint Cinnamon dated entry, Fedora/Arch/CachyOS suggested.
U coexistence/CO029 | R=P024:27 | Dev vs leisure: one Linux for dev (Windows/WSL not equivalent), Windows home avoids troubleshooting; wired MMO more stable on Windows per report; separate LoL keeps Windows; Fedora user boots spare Win11 when frustrated to remember why left.
U coexistence/CO030 | R=P024:28 | Hybrid devices: Linux daily since Dec less annoying despite limits; laptop Win10 LTSC dualboot for car diagnostics, PC debloated Win11 for VR and possible Fusion.
U coexistence/CO031 | R=P024:29 | Dell5290 2-in-1 Debian: wrong IR camera, headset configured then hiss, random corner touch failure, poor touch keyboard/thermal management, Dell Power Manager Windows-only; random wake in bag overheated and allegedly killed SSD (causal attribution only); distrohopping incl Arch failed, Win10 LTSC return works, Debian home server fine without daily interaction.
U coexistence/CO032 | R=P024:30 | Kubuntu Sep2025: repeated temptation to revert but found alternatives, accustomed, helps Steam Deck/handheld friends; separate report optimized distro for hardware unspecified.
U coexistence/CO033 | R=P024:31 | After20y Linux desktop one switched main desktop Windows ~2y ago and likes it, continues daily Linux laptop/WSL/server administration.
U coexistence/CO034 | R=P024:32 | CachyOS Wayland 2K/4K laptops: fractional scaling makes dev app/game UI too small, Arctis Pro Wireless/Audeze Maxwell mics fail, no fix found, Win11 until fixed.
U coexistence/CO035 | R=P024:33 | One commenter accepts sacrifices to break monopoly; unclear antecedent of built for Windows, value judgment not benchmark.

## Adobe and Flash compatibility, historical advice
X coexistence/CO036 | R=P009:28 | -> creative/CR080
X coexistence/CO037 | R=P009:29 | -> creative/CR082
X coexistence/CO038 | R=P009:30 | -> creative/CR079
X coexistence/CO039 | R=P009:31 | -> creative/CR079
X coexistence/CO040 | R=P009:36 | -> creative/CR079

## Linux guest on Windows Hyper-V
U coexistence/CO041 | R=E006:5 | Dec2026 Ubuntu24.04 LTS fresh Win11 Hyper-V guest, installer updated, apt-get install xosview during install worked; crash at finished/reboot prompt, image https://i.redd.it/qypd9v29ao6i1.png unread; OP chose LTS business cycle over Arch/PopOS, left Linux2011 after10y waiting. Suspects incomplete installer update, plans retry without latest installer and report to Canonical if retry reboots (as stated); host SFC/DISM suggested, outcome unknown.
U coexistence/CO042 | R=E006:6 | Azure labs require real VM/child VMs/differencing disks/upload Azure; WSL2 nonGUI suggestion, QEMU nested virtualization possible claim, VirtualBox GPL core commercial-use suggestion. OP says Ubuntu26.04 CLI fine but Wayland Hyper-V guest tools incompatible: tiny window, missing clipboard/audio/fullscreen. Requests Microsoft Wayland support; X11 tools tuned by Microsoft/Canonical for Ubuntu previously worked Mint; forthcoming Mint Cinnamon27 Ubuntu26.04 base X11 suggestion expected within weeks (dated, untested).
U coexistence/CO043 | R=E006:7 | Counterexamples: Arch user never panic, Ubuntu LTS ~100 field computers no panic, 24LTS production countless servers/personal miniPC24/7 no panic; VM/user/graphics drivers suspected; hardware99% nonreproducible-panic claim unestablished, reproducible trigger should affect many users opinion; QEMU/KVM Windows BSOD setup counterexample, remote GUI VM complexity; even1000 no failures no universal stability proof.

