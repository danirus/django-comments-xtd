import {
  get_login_url,
  get_react_url,
  ReactionsPanelHandler,
  TooltipHandler
} from "./utils.js";


export default class ReactionHandler {
  constructor(config_el) {
    this.cfg_el = config_el;
    this.is_guest = this.cfg_el.dataset.djcxIsGuestUser === "1";  // If anon.
    this.is_input_allowed = this.cfg_el.dataset.djcxIsInputAllowed === "1";
    this.login_url = get_login_url(this.cfg_el, this.is_guest);
    this.react_url = get_react_url(this.cfg_el, this.is_guest);

    const qs_reactions_panel = '[data-djcx-action="toggle-reactions-panel"]';
    this.reactions_panel_handler = new ReactionsPanelHandler({
      query_selection: qs_reactions_panel,
      is_guest: this.is_guest,
      login_url: this.login_url,
      react_url: this.react_url,
      reaction_tooltips: this.tooltip_handler,
    });
    this.reactions_panel_handler.initialize();
  }
}
