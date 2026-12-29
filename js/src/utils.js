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
    // Receives a querySelector string and
    // enables tooltips for matching elements.
    this.query_selection = query_selection;
    this.instances = new Map();

    this.show_event = this.show_event.bind(this);
    this.hide_event = this.hide_event.bind(this);

    // Pending, changes to make it work for mobile devices.
    // So far detect whether it is in a touch device.
    this.isTouchDevice = (
      ('ontouchstart' in globalThis)
      || (navigator.maxTouchPoints > 0)
      || (navigator.msMaxTouchPoints > 0)
    );
  }

  initialize() {
    const matching_elems = document.querySelectorAll(this.query_selection);
    for (const elem of matching_elems) {
      const cmid = elem.dataset.comment;
      const code = (elem.dataset.reaction !== undefined)
        ? elem.dataset.reaction
        : "flag";
      this.instances.set(`${cmid}-${code}`, elem);
      this.add_event_listeners(elem);
    }
  }

  update(query_selection) {
    // Update query_selection matching elements.
    // Triggered after a user interaction, so that a new
    // group of reactions, their counters and associated tooltips
    // get properly updated.
    for (const el of document.querySelectorAll(query_selection)) {
      const cmid = el.dataset.comment;
      const code = (el.dataset.reaction !== undefined)
        ? el.dataset.reaction
        : "flag";
      const key = `${cmid}-${code}`;
      if (this.instances.has(key)) {
        this.remove_event_listeners(this.instances.get(key));
      }
      this.add_event_listeners(el);
      this.instances.set(key, el);
    }
  }

  add_event_listeners(target_el) {
    const event_list = [
      ['mouseenter', this.show_event],
      ['mouseleave', this.hide_event],
      ['focus', this.show_event],
      ['blur', this.hide_event],
    ];
    for (const [event, listener] of event_list) {
      target_el.addEventListener(event, listener);
    };
  }

  remove_event_listeners(target_el) {
    const event_list = [
      ['mouseenter', this.show_event],
      ['mouseleave', this.hide_event],
      ['focus', this.show_event],
      ['blur', this.hide_event],
    ];
    for (const [event, listener] of event_list) {
      target_el.removeEventListener(event, listener);
    }
  }

  updatePosition(target_el) {
    const tooltip_el = target_el.nextElementSibling;
    const arrow_el = tooltip_el.querySelector(".arrow");
    computePosition(target_el, tooltip_el, {
      placement: 'right',
      middleware: [
        offset(8),
        flip(),
        shift({ padding: 8 }),
        arrow({ element: arrow_el })
      ],
    }).then(({ x, y, placement, middlewareData }) => {
      Object.assign(tooltip_el.style, {
        left: `${x}px`,
        top: `${y}px`,
      });
      const { x: arrowX, y: arrowY } = middlewareData.arrow;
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
    });
  }

  show_event(event) {
    const target_el = event.target;
    const tooltip_el = target_el.nextElementSibling;
    tooltip_el.style.display = 'block';
    this.updatePosition(target_el);
  }

  hide_event(event) {
    const target_el = event.target;
    const tooltip_el = target_el.nextElementSibling;
    tooltip_el.style.display = '';
  }
}


export class ReactionsPanelHandler extends TooltipHandler {
  constructor({
    query_selection, is_guest, login_url, react_url, reaction_tooltips
  } = opts) {
    super(query_selection);
    this.is_guest = is_guest;
    this.login_url = login_url;
    this.react_url = react_url;
    this.reaction_tooltips = reaction_tooltips;

    // To hide a reactions panel tooltip, checking the
    // attribute `data-djcx-pinned` on the target.
    this.hide_element = this.hide_element.bind(this);

    this.on_react_btn_click = this.on_react_btn_click.bind(this);
    this.on_react_btn_mouseover = this.on_react_btn_mouseover.bind(this);
    this.on_react_btn_mouseout = this.on_react_btn_mouseout.bind(this);

    // Close tooltips when clicking on the document.
    document.addEventListener("click", (ev) => {
      for (const [index, element] of this.instances.entries()) {
        this.hide_element(element);
      }
    });
    document.addEventListener("keydown", (ev) => {
      if (ev.key === "Escape") {
        for (const [index, element] of this.instances.entries()) {
          this.hide_element(element);
        }
      }
    });
  }

  add_event_listeners(target_el) {
    // Called with every element matching this.query_selection.
    //
    target_el.addEventListener("click", (ev) => {
      ev.preventDefault();
      ev.stopPropagation();
      if (ev.target.dataset.djcxPinned == "true") {
        ev.target.dataset.djcxPinned = false;
        this.hide_event(ev);
      } else {
        const cmid = ev.target.dataset.comment;
        ev.target.dataset.djcxPinned = true;
        this.activate_emoji_buttons(cmid);
        this.show_event(ev);
      }
    });

    // Keep it open when clicking inside the tooltip.
    const tooltip_el = target_el.nextElementSibling;
    tooltip_el.addEventListener("click", (ev) => ev.stopPropagation());

    // Add event listeners on the buttons of the panel.
    const buttons = tooltip_el.querySelectorAll("button");
    for (const btn of buttons) {
      btn.addEventListener("click", this.on_react_btn_click);
      btn.addEventListener("mouseover", this.on_react_btn_mouseover);
      btn.addEventListener("mouseout", this.on_react_btn_mouseout);
    }
  }

  hide_element(el) {
    if (el.dataset.djcxPinned == "true") {
      el.dataset.djcxPinned = false;
      el.nextElementSibling.style.display = '';
    }
  }

  activate_emoji_buttons(cmid) {
    const cm_rcs_qs = `#cm-reactions-${cmid}`;
    const cm_rcs_el = document.querySelector(cm_rcs_qs);
    if (cm_rcs_el == undefined)
      return;

    const panel_qs = `#cm-feedback-${cmid} .reactions-panel-tooltip`
    const panel_el = document.querySelector(panel_qs);
    const active_rcs = cm_rcs_el.querySelector(".active-reactions");
    for (const btn of panel_el.querySelectorAll("button[data-code]")) {
      btn.classList.remove("active");
    }

    const reactions = active_rcs.dataset.djcxUserReactions;
    if (reactions && reactions.length > 0) {
      const reaction_list = reactions.split(",");
      for (const reaction of reaction_list) {
        const qs_btn = `button[data-code="${reaction}"]`;
        const btn = panel_el.querySelector(qs_btn);
        if (btn) {
          btn.classList.add("active");
        }
      }
    }
  }

  on_react_btn_click(event) {
    if (this.is_guest) {
      globalThis.location.href = `${this.login_url}?next=${this.next_url}`;
    } else {
      const code = event.target.dataset.code;
      // Extract `comment_id`.
      // Too tedious and dependant on current structure...
      const qs_reactions_block = 'div.reactions-block';
      const reactions_block_el = event.target.closest(qs_reactions_block);
      const anchor_el = reactions_block_el.querySelector(
        'a[data-djcx-action="toggle-reactions-panel"]'
      )
      const comment_id = anchor_el.dataset.comment;
      const react_url = this.react_url.replace("0", comment_id);
      const formData = new FormData();
      formData.append("reaction", code);
      formData.append("csrfmiddlewaretoken", get_cookie("csrftoken"));

      fetch(react_url, {
        method: "POST",
        cache: "no-cache",
        credentials: "same-origin",
        headers: {
          "X-Requested-With": "XMLHttpRequest",
        },
        body: formData
      }).then(response => this.handle_reactions_response(response));
    }
  }

  on_react_btn_mouseover(event) {
    // Find upwards containing `div.reactions-panel-tooltip`.
    // Then select the `.title` and change the `textContent`.
    const parent_div = event.target.closest("div.reactions-panel-tooltip");
    const title = parent_div.querySelector(".title");
    if (!title.dataset.originalValue)
      title.dataset.originalValue = title.textContent;
    title.textContent = event.target.dataset.title;
  }

  on_react_btn_mouseout(event) {
    // Find upwards containing `div.reactions-panel-tooltip`.
    // Then select the `.title` and change the `textContent`.
    const parent_div = event.target.closest("div.reactions-panel-tooltip");
    const title = parent_div.querySelector(".title");
    title.textContent = title.dataset.originalValue;
  }

  async handle_reactions_response(response) {
    const data = await response.json();
    const cm_feedback_qs = `#cm-feedback-${data.comment_id}`;
    const cm_reactions_qs = `#cm-reactions-${data.comment_id}`;
    if (response.status === 200 || response.status === 201) {
      const cm_reactions_el = document.querySelector(cm_reactions_qs);
      if (cm_reactions_el) {  // At least another reaction is displayed.
        if (data.html.length === 0) {  // No more reactions listed.
          cm_reactions_el.remove();
        } else {  // Add the new list of reactions.
          cm_reactions_el.innerHTML = data.html;
          this.reaction_tooltips.update(`${cm_reactions_qs} .reaction`);
        }
      } else {  // Create the <div class="reactions">.
        const cm_feedback_el = document.querySelector(cm_feedback_qs);
        const div_reactions = document.createElement("div");
        div_reactions.classList.add("reactions");
        div_reactions.setAttribute("id", `cm-reactions-${data.comment_id}`);
        cm_feedback_el.insertBefore(div_reactions, cm_feedback_el.firstChild);
        div_reactions.innerHTML = data.html;
        this.reaction_tooltips.update(`${cm_reactions_qs} .reaction`);
      }
      this.activate_emoji_buttons(data.comment_id);
    } else if (response.status > 400) {
      alert(
        "Something went wrong and your comment reaction could not " +
        "be processed. Please, reload the page and try again."
      );
    }
  }
}
