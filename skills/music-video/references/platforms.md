# Delivery and exports

Load at delivery time. Choose framing for the requested destination and the image, not for an archetype. If the destination is unspecified, the full-video default is 1920×1080 at 30 fps. A vertical social edit, square composition, or another frame rate is an intentional alternative.

## Verify constraints rather than copying old limits

Upload limits vary by account, region, posting route, and product changes. Check the relevant official guidance and the actual upload interface when a limit matters. Do not force a fixed-duration social cut, guess current caps, or claim every platform expects the same encoding/range.

- [X video guidance](https://help.x.com/en/using-x/x-videos)
- [TikTok Help Center](https://support.tiktok.com/)
- [Instagram Help Center](https://help.instagram.com/)
- [YouTube upload encoding recommendations](https://support.google.com/youtube/answer/1722171)
- [YouTube Shorts guidance](https://support.google.com/youtube/answer/10059070)

Retain a full-duration master, including the source audio tail. Make only requested derivatives or those required by a verified delivery constraint. A shorter edit should have an authored beginning/end and matching picture/sound boundaries, not simply stop at the platform's maximum number.

## Reframe, do not blindly crop

Check the destination's actual overlay areas and preview crops. `SAFE` in the starter is a project margin, not a guarantee about every feed. Recompose focal subjects and necessary text for each aspect; background overflow can be deliberate. Requested credits must survive their intended view, but no credits, artist/title labels, watermark, or final title card are required by default.

If muted previews matter, make a strong intentional thumbnail or cover frame. The film itself may still begin with a deliberate dark or quiet image. Do not fill it with labels to satisfy a presumed feed convention.

## Encode only when needed

Inspect the master first: codec, pixel format, color tags, dimensions, frame rate, duration, audio stream, and file size. Do not assume Remotion output is full-range or apply a range conversion without checking. Preserve correct color interpretation; verify any conversion visually and through metadata.

If a compatible H.264/AAC MP4 derivative is needed and system FFmpeg supports the required encoders, this is a starting command, not a universal platform certification:

```bash
ffmpeg -y -i out/master.mp4 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart out/upload.mp4
```

Do not transcode an already suitable master without a delivery reason. If a file-size budget applies, choose bitrate from the verified duration and size budget, leaving space for audio/container overhead, then measure the actual output. A maximum bitrate flag alone is not an exact file-size guarantee.

For excerpts, prefer authoring an explicit composition/edit so timing, analysis, picture, and sound share the same source mapping. If post-encoding a cut, verify boundary accuracy and audio continuity; do not fade or trim the source silently. Avoid repeated lossy encodes.

## Check and hand over

Use the available probe and full decoder; see `stack.md`. Confirm streams, duration, first/last frames, tail, color, and sync on the encoded file, not just the composition. Watch it with sound where possible. If upload testing is authorized, inspect the platform's processed result as well; a local decode cannot prove platform acceptance or final transcode quality.

Deliver clear paths for the master, requested variants, and editable project. State actual checks and remaining limits. Do not guarantee reach, virality, licensing clearance, or platform acceptance.

For rights or commercial use questions, check the actual audio/asset permissions and [Remotion licensing](https://www.remotion.dev/license). Do not repeat an unverified company-size threshold or dated licensing claim. Do not derail every authorized original-song project with a generic warning, but flag a specific unresolved permission when it affects delivery.
