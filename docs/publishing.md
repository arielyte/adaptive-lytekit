# M6.1 publication review

The proposed GitHub tag is `v2.0.0-m6.1` and the title is **Adaptive Lytekit 2.0.0-m6.1**. Mark it as a prerelease and leave the latest stable designation alone. The release uses the [MIT License](../LICENSE). Review the destination, exact commit and assets before publishing. Confirm a private reporting route, then review the outgoing tree and newly exposed history before any publication. For reporting setup, see the [security policy](../SECURITY.md).

The release assets are the portable bundle ZIP, the three standalone ZIPs, and their shared `SHA256SUMS`. The bundle contains a second checksum list for its extracted files. Review both checksum lists and the [release notes](release-2.0.0-m6.1.md). Keep private trials outside the outgoing tree and bundle.

## Commands for a separately approved publication

Use the exact approved destination and asset directory. This assumes the reviewed commit and tag have already reached that destination through a separately approved operation. Recheck that the tag identifies the reviewed commit. These commands contact GitHub. Draft creation uploads the assets to the repository.

```bash
repo='OWNER/adaptive-model-router'
assets='/path/to/reviewed/assets'
tag='v2.0.0-m6.1'
(cd "$assets" && sha256sum -c SHA256SUMS)

gh release create "$tag" --repo "$repo" --verify-tag --draft --prerelease --latest=false \
  --title 'Adaptive Lytekit 2.0.0-m6.1' --notes-file docs/release-2.0.0-m6.1.md \
  "$assets/adaptive-lytekit-2.0.0-m6.1.zip" "$assets/adaptive-agent-orchestrator.zip" \
  "$assets/adaptive-execution-controller.zip" "$assets/adaptive-model-router.zip" "$assets/SHA256SUMS"
```

Review the draft and verify its uploaded assets against the local checksums before requesting approval to publish it. With that approval, publish the reviewed draft.

```bash
gh release edit "$tag" --repo "$repo" --draft=false --prerelease --latest=false
```

The release deliberately uses an existing tag so the CLI cannot select the default branch as the release target. [Create release reference](https://cli.github.com/manual/gh_release_create), [edit release reference](https://cli.github.com/manual/gh_release_edit).
