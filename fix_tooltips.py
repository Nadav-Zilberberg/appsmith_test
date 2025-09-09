import os

def insert_code(file_path, code, anchor, position='before'):
    with open(file_path, 'r') as f:
        content = f.read()
    
    if anchor in content:
        if position == 'before':
            content = content.replace(anchor, code + anchor, 1)
        else: # after
            content = content.replace(anchor, anchor + code, 1)
    
    with open(file_path, 'w') as f:
        f.write(content)

def replace_code(file_path, old_code, new_code):
    with open(file_path, 'r') as f:
        content = f.read()
    
    content = content.replace(old_code, new_code)
    
    with open(file_path, 'w') as f:
        f.write(content)

def prepend_code(file_path, code):
    with open(file_path, 'r') as f:
        content = f.read()
    
    if code.strip() not in content:
        with open(file_path, 'w') as f:
            f.write(code + content)

# 1. Modify headless tooltip
headless_path = 'app/client/packages/design-system/headless/src/components/Tooltip/src/TooltipContent.tsx'
helper_function = """function getFullscreenElement() {
  return (
    document.fullscreenElement ||
    document.webkitFullscreenElement ||
    document.mozFullScreenElement ||
    document.msFullscreenElement
  );
}

"""
prepend_code(headless_path, helper_function)
insert_code(headless_path, '  const fullscreenElement = getFullscreenElement();\\n\\n', '  const root = context.refs.domReference.current?.closest(', 'before')
replace_code(headless_path, '<FloatingPortal root={rootProp ?? root}>', '<FloatingPortal root={rootProp ?? fullscreenElement ?? root}>')


# 2. Modify ads tooltip
ads_path = 'app/client/packages/design-system/ads/src/Tooltip/Tooltip.tsx'
prepend_code(ads_path, helper_function)
get_container_logic = """
  const getTooltipContainer = () => {
    const fullscreenElement = getFullscreenElement();
    if (fullscreenElement) {
      return fullscreenElement;
    }
    return document.body;
  };
"""
insert_code(ads_path, get_container_logic, 'function Tooltip(props: TooltipProps) {', 'after')
insert_code(ads_path, '\\n      getTooltipContainer={getTooltipContainer}', '    <RcTooltip', 'after')


# 3. Modify editor tooltip
editor_path = 'app/client/src/components/editorComponents/Tooltip.tsx'
new_editor_tooltip_content = """import { Tooltip as BlueprintTooltip } from "@blueprintjs/core";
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
"""
with open(editor_path, 'w') as f:
    f.write(new_editor_tooltip_content)

