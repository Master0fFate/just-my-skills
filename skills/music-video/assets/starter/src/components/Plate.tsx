import type { CSSProperties, ReactNode } from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { useScene } from "../lib/clock";
import { mix } from "../lib/motion";

type PlateProps = {
  name: string;
  zoom?: [number, number];
  pan?: [number, number];
  exposure?: number;
  saturation?: number;
  contrast?: number;
  tint?: string;
  tintAmount?: number;
  origin?: string;
  style?: CSSProperties;
  children?: ReactNode;
};

export const Plate = ({
  name,
  zoom = [1.06, 1.16],
  pan = [0, 0],
  exposure = 1,
  saturation = 1,
  contrast = 1,
  tint = "transparent",
  tintAmount = 0,
  origin = "50% 50%",
  style,
  children,
}: PlateProps) => {
  const { progress } = useScene();
  const scale = mix(zoom[0], zoom[1], progress);
  const file = /\.[a-z0-9]{2,5}$/i.test(name) ? name : `${name}.png`;
  return (
    <AbsoluteFill style={{ overflow: "hidden", ...style }}>
      <Img
        src={staticFile(`plates/${file}`)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transformOrigin: origin,
          transform: `translate(${mix(0, pan[0], progress)}px, ${mix(0, pan[1], progress)}px) scale(${scale})`,
          filter: `saturate(${saturation}) contrast(${contrast}) brightness(${exposure})`,
        }}
      />
      {tintAmount > 0 && <AbsoluteFill style={{ background: tint, mixBlendMode: "soft-light", opacity: tintAmount }} />}
      {children}
    </AbsoluteFill>
  );
};
