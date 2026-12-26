import { getAudioDurationInSeconds } from "@remotion/media-utils";
import { Composition, staticFile } from "remotion";
import { AUDIO, FPS, HEIGHT, WIDTH } from "./config";
import { DURATION } from "./lib/song";
import { Video } from "./Video";

export const Root = () => (
  <Composition
    id="Video"
    component={Video}
    durationInFrames={Math.max(1, Math.ceil(DURATION * FPS))}
    fps={FPS}
    width={WIDTH}
    height={HEIGHT}
    calculateMetadata={async () => {
      let audioDuration: number;
      try {
        audioDuration = await getAudioDurationInSeconds(staticFile(AUDIO));
      } catch (error) {
        throw new Error(`Could not read audio duration for public/${AUDIO}. Add the source audio and check AUDIO in src/config.ts. ${String(error)}`);
      }
      if (!Number.isFinite(audioDuration) || audioDuration <= 0) {
        throw new Error(`Invalid audio duration for public/${AUDIO}: ${audioDuration}`);
      }
      if (!Number.isFinite(DURATION) || DURATION <= 0 || Math.abs(DURATION - audioDuration) > 0.1) {
        throw new Error(`src/data/song.json duration (${DURATION}s) does not match public/${AUDIO} (${audioDuration}s). Update song.json with the actual audio duration in seconds.`);
      }
      return { durationInFrames: Math.max(1, Math.ceil(Math.max(DURATION, audioDuration) * FPS)) };
    }}
  />
);
