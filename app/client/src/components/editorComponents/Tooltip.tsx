import { Tooltip as BlueprintTooltip } from "@blueprintjs/core";
import type { ITooltipProps } from "@blueprintjs/core";
import React from "react";

function getFullscreenElement() {
  return (
    document.fullscreenElement ||
    document.webkitFullscreenElement ||
    document.mozFullScreenElement ||
    document.msFullscreenElement
  );
}

const Tooltip = (props: ITooltipProps) => {
  const fullscreenElement = getFullscreenElement();
  return (
    <BlueprintTooltip
      {...props}
      portalContainer={
        (fullscreenElement as HTMLElement) ?? document.body
      }
    />
  );
};

export default Tooltip;
