import { arrow, computePosition, flip, offset, shift } from '@floating-ui/dom';

export function get_cookie(name) {
  let cookie_value;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (const cookie of cookies) {
      // Does this cookie string begin with the name we want?
      if (cookie.slice(0, name.length + 1) === (name + '=')) {
        cookie_value = decodeURIComponent(cookie.slice(name.length + 1));
        break;
      }
    }
  }
  return cookie_value;
}

export function get_login_url(config_el, is_guest) {
  const url = config_el.dataset.djcxLoginUrl;
  if ((url == undefined || url.length === 0) && is_guest) {
    throw new Error("Cannot find the [data-login-url] attribute.");
  }
  return url;
}

export function get_react_url(config_el, is_guest) {
  const url = config_el.dataset.djcxReactUrl;
  if (url == undefined || url.length === 0) {
    if (is_guest) {
      console.info("Couldn't find the data-react-url attribute, " +
        "but the user is anonymous. She has to login first in " +
        "order to post comment reactions.");
    } else {
      throw new Error("Cannot initialize reactions panel => The " +
        "[data-react-url] attribute does not exist or is empty.");
    }
  }
  return url;
}

export function get_vote_url(config_el, is_guest) {
  const url = config_el.dataset.djcxVoteUrl;
  if (url == undefined || url.length === 0) {
    if (is_guest) {
      console.info("Couldn't find the data-vote-url attribute, " +
        "but the user is anonymous. She has to login first in " +
        "order to vote for comments.");
    } else {
      throw new Error("Cannot initialize comment voting => The " +
        "[data-vote-url] attribute does not exist or is empty.");
    }
  }
  return url;
}

export function get_flag_url(config_el, is_guest) {
  const url = config_el.dataset.djcxFlagUrl;
  if (url == undefined || url.length === 0) {
    if (is_guest) {
      console.info("Couldn't find the data-flag-url attribute, " +
        "but the user is anonymous. She has to login first in " +
        "order to flag comments.");
    } else {
      throw new Error("Cannot initialize comment flagging => The " +
        "[data-flag-url] attribute does not exist or is empty.");
    }
  }
  return url;
}

// From:
// https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest
//
export async function digest_loc() {
  const href = URL.parse(globalThis.location.href);
  // Encode as (utf-8) Uint8Array.
  const uint8 = new TextEncoder().encode(href.pathname);
  const hash_buf = await globalThis.crypto.subtle.digest("SHA-256", uint8);
  // Convert buffer to byte array.
  const hash_arr = Array.from(new Uint8Array(hash_buf));
  const hash_hex = hash_arr
    .map((b) => b.toString(16).padStart(2, "0"))
    .join(""); // Convert bytes to hex string.
  return hash_hex;
}


export class TooltipHandler {
  constructor(query_selection) {
    // Receives a querySelector string and enables
    // tooltips for all the matching elements.
    this.query_selection = query_selection;
    this.show_tooltip = this.show_tooltip.bind(this);
    this.hide_tooltip = this.hide_tooltip.bind(this);
    this.update();
  }

  update() {
    for (const el of document.querySelectorAll(this.query_selection)) {
      const tooltip_el = el.nextElementSibling;
      const arrow_el = tooltip_el.querySelector(".arrow");
      computePosition(el, tooltip_el, {
        placement: 'right',
        middleware: [
          offset(6),
          flip(),
          shift({padding: 5}),
          arrow({element: arrow_el})
        ],
      }).then(({ x, y, placement, middlewareData }) => {
        Object.assign(tooltip_el.style, {
          left: `${x}px`,
          top: `${y}px`,
        });
        const {x: arrowX, y: arrowY} = middlewareData.arrow;
        const staticSide = {
          top: 'bottom',
          right: 'left',
          bottom: 'top',
          left: 'right',
        }[placement.split("-")[0]];
        Object.assign(arrow_el.style, {
          left: arrowX == undefined ? '' : `${arrowX}px`,
          top: arrowY == undefined ? '' : `${arrowY}px`,
          right: '',
          bottom: '',
          [staticSide]: '-4px',
        });
        const event_list = [
          ['mouseenter', this.show_tooltip],
          ['mouseleave', this.hide_tooltip],
          ['focus', this.show_tooltip],
          ['blur', this.hide_tooltip],
        ];
        for (const [event, listener] of event_list) {
          el.addEventListener(event, listener);
        };
      });
    }
  }

  show_tooltip(event) {
    const el = event.target;
    const tooltip_el = el.nextElementSibling;
    tooltip_el.style.display = 'block';
    this.update();
  }

  hide_tooltip(event) {
    const el = event.target;
    const tooltip_el = el.nextElementSibling;
    tooltip_el.style.display = '';
  }
}
