# EBS Storage Management Lab

## Overview

This lab demonstrates how to create, configure, attach, format, mount, and persist an Amazon Elastic Block Store (EBS) volume on an Amazon EC2 Linux instance.

The lab also includes troubleshooting an Availability Zone mismatch between the EC2 instance and the EBS volume.

## Scenario

A Linux server requires additional persistent storage for application data. The existing EC2 instance does not have sufficient storage available, so an additional EBS volume must be provisioned and mounted.

The storage must remain available after a server reboot.

## Objectives

* Create an EBS volume
* Configure the volume in the correct Availability Zone
* Apply resource tags
* Attach the EBS volume to an EC2 instance
* Identify the new block device from Linux
* Create a filesystem
* Create a mount point
* Mount the EBS volume
* Verify available storage
* Configure persistent mounting with `/etc/fstab`
* Verify the configuration
* Troubleshoot an Availability Zone mismatch

## Environment

| Component         | Configuration             |
| ----------------- | ------------------------- |
| Cloud Provider    | Amazon Web Services (AWS) |
| Service           | Amazon EC2                |
| Storage           | Amazon EBS                |
| Region            | `us-east-2`               |
| Availability Zone | `us-east-2c`              |
| Operating System  | Ubuntu Linux              |
| Access Method     | SSH                       |
| Filesystem        | ext4                      |
| Mount Point       | `/mnt/ebs-data`           |

## Architecture

```text
                 AWS
                  |
          ┌───────┴────────┐
          │   us-east-2    │
          │                │
          │  us-east-2c   │
          │                │
          │  ┌─────────┐   │
          │  │  EC2    │   │
          │  │ Ubuntu  │   │
          │  └────┬────┘   │
          │       │        │
          │       │ Attach │
          │       ▼        │
          │  ┌─────────┐   │
          │  │   EBS   │   │
          │  │ Volume  │   │
          │  └─────────┘   │
          └────────────────┘
```

## Troubleshooting

During the initial configuration, the EBS volume was created in:

```text
us-east-2a
```

while the EC2 instance was located in:

```text
us-east-2c
```

The volume could not be attached because an EBS volume must be in the same Availability Zone as the EC2 instance.

### Resolution

A new EBS volume was created in:

```text
us-east-2c
```

The volume could then be attached successfully to the EC2 instance.

## Linux Configuration

After attaching the volume, the Linux system was checked using:

```bash
lsblk
```

The new block device was identified and formatted with `ext4`.

A mount point was then created:

```text
/mnt/ebs-data
```

The volume was mounted and verified using:

```bash
df -h
```

Finally, `/etc/fstab` was configured so the volume would automatically mount after reboot.

## Verification

The following were verified:

* EBS volume state changed to `In-use`
* New block device appeared in Linux
* Filesystem was created successfully
* Mount point was accessible
* `df -h` displayed the mounted volume
* `/etc/fstab` contained the persistent mount configuration
* `mount -a` completed successfully
* The volume remained available after reboot

## Skills Demonstrated

* AWS EC2
* Amazon EBS
* AWS Availability Zones
* Cloud storage management
* Linux block-device management
* Filesystem creation
* Linux mounting
* `/etc/fstab`
* Persistent storage configuration
* Troubleshooting
* AWS resource tagging
* Basic cloud infrastructure administration

## Evidence

Screenshots are in the `screenshots/` directory. The captions below describe what each image shows.

![EC2 instance ubuntu-web-server, running, type t2.micro.](screenshots/001-ec-instance.png)

*Screenshot 001: EC2 instance `ubuntu-web-server`, running, type `t2.micro`.*

![New 10 GiB gp3 EBS volume in us-east-2c, state Available, not yet attached.](screenshots/002-ebs-volume-created.png)

*Screenshot 002: New 10 GiB gp3 EBS volume in `us-east-2c`, state Available, not yet attached.*

![The volume is now In-use, attached to ubuntu-web-server as /dev/sdf.](screenshots/003-ebs-volume-attached.png)

*Screenshot 003: The volume is now In-use, attached to `ubuntu-web-server` as `/dev/sdf`.*

![lsblk: the new 10G disk xvdf appears with no partitions or mount point.](screenshots/004-volume-availability-zone.png)

*Screenshot 004: `lsblk`: the new 10G disk `xvdf` appears with no partitions or mount point.*

![lsblk -f: xvdf has no filesystem yet.](screenshots/005-ebs-volume-tagged.png)

*Screenshot 005: `lsblk -f`: `xvdf` has no filesystem yet.*

![sudo mkfs.ext4 /dev/xvdf, then lsblk -f shows xvdf as ext4.](screenshots/006-ebs-volume-available.png)

*Screenshot 006: `sudo mkfs.ext4 /dev/xvdf`, then `lsblk -f` shows `xvdf` as `ext4`.*

![Mount point directory created with sudo mkdir /data.](screenshots/007-attach-ebs-volume.png)

*Screenshot 007: Mount point directory created with `sudo mkdir /data`.*

![sudo mount /dev/xvdf /data, then df -h lists /dev/xvdf (9.8G) mounted on /data.](screenshots/008-ebs-volume-attached.png)

*Screenshot 008: `sudo mount /dev/xvdf /data`, then `df -h` lists `/dev/xvdf` (9.8G) mounted on `/data`.*

![A test file written to /data and read back: "EBS Storage test".](screenshots/009-linux-block-device.png)

*Screenshot 009: A test file written to `/data` and read back: "EBS Storage test".*

![sudo blkid /dev/xvdf shows the volume's UUID and type ext4.](screenshots/010-ebs-volume-formatted.png)

*Screenshot 010: `sudo blkid /dev/xvdf` shows the volume's UUID and type `ext4`.*

![/etc/fstab open in nano with a UUID line that mounts the volume at /data (ext4 defaults,nofail 0 2).](screenshots/011-ebs-mount-point-created.png)

*Screenshot 011: `/etc/fstab` open in nano with a UUID line that mounts the volume at `/data` (`ext4 defaults,nofail 0 2`).*

![sudo systemctl daemon-reload and sudo mount -a, then df -h shows /dev/xvdf mounted on /data.](screenshots/012-ebs-volume-mounted.png)

*Screenshot 012: `sudo systemctl daemon-reload` and `sudo mount -a`, then `df -h` shows `/dev/xvdf` mounted on `/data`.*

![A fresh SSH login followed by df -h. The list shown does not include /dev/xvdf or /data. The screenshot does not show why.](screenshots/013-fstab-configuration.png)

*Screenshot 013: A fresh SSH login followed by `df -h`. The list shown does not include `/dev/xvdf` or `/data`. The screenshot does not show why.*

![ls -l /data shows lost+found and test-file.txt, and cat prints "EBS Storage test".](screenshots/014-ebs-persistent-mount-verified.png)

*Screenshot 014: `ls -l /data` shows `lost+found` and `test-file.txt`, and `cat` prints "EBS Storage test".*

### Where the screenshots and this write-up differ

* **Mount point:** the screenshots show the volume mounted at `/data`. This README, `commands.md`, `deployment-notes.md` and `support-ticket.md` say `/mnt/ebs-data`.
* **Availability Zone mismatch:** the volume created in `us-east-2a` that could not be attached is **not pictured**. The only volume pictured is in `us-east-2c`.
* **Resource tags:** **not pictured**. The volume screenshots do not show a tags section.
* **Reboot test:** **not pictured**. Screenshot 013 is a fresh login where the volume is not listed in `df -h`, and the files do not show whether a reboot happened.
* **File names:** from `004` onward the file names describe a different step than the image shows. For example, `004-volume-availability-zone.png` shows `lsblk`. The captions above describe the images themselves.
