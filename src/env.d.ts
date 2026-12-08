interface ImportMetaEnv {
  /** Set by the preview workflows. Shows the preview bar and adds noindex. */
  readonly PUBLIC_PREVIEW_LABEL?: string;
  /** The studio's key for Zásilkovna's pickup-point widget (public, used in the browser). */
  readonly PUBLIC_PACKETA_API_KEY?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
