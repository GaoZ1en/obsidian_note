import { PluginSettingTab, Setting } from "obsidian";
import type { App } from "obsidian";
import type MarkdownFormatterPlugin from "./main";
import type { FormatterOptions } from "./types";
import { DEFAULT_FORMATTER_OPTIONS } from "./types";

export type MarkdownFormatterSettings = FormatterOptions & { allowLabelRerender: boolean };

export const DEFAULT_SETTINGS: MarkdownFormatterSettings = {
  ...DEFAULT_FORMATTER_OPTIONS,
  allowLabelRerender: true
};

export class FormatterSettingTab extends PluginSettingTab {
  constructor(app: App, private readonly plugin: MarkdownFormatterPlugin) {
    super(app, plugin);
  }

  override display(): void {
    const { containerEl } = this;
    containerEl.empty();

    containerEl.createEl("h2", { text: "formatter" });

    new Setting(containerEl)
      .setName("Format on open")
      .setDesc("Apply conservative formatting when a Markdown file is opened.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.formatOnOpen).onChange(async (value) => {
          this.plugin.settings.formatOnOpen = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Confirm manual format")
      .setDesc("Show a diff before applying the Format current note command.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.confirmManualFormat).onChange(async (value) => {
          this.plugin.settings.confirmManualFormat = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Format on save")
      .setDesc("Apply conservative formatting when Obsidian emits an editor-save event.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.formatOnSave).onChange(async (value) => {
          this.plugin.settings.formatOnSave = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Allow equation label re-rendering")
      .setDesc("Let MathJax render the same \\label again in Live Preview. This also hides genuine duplicate-label errors across the vault. Reopen the note to refresh existing equations.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.allowLabelRerender).onChange(async (value) => {
          this.plugin.settings.allowLabelRerender = value;
          this.plugin.updateLabelHandling();
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Normalize math delimiters")
      .setDesc("Convert inline \\(...\\) to $...$ and display math to $$...$$ blocks.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.normalizeMathDelimiters).onChange(async (value) => {
          this.plugin.settings.normalizeMathDelimiters = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Wrap simple display math in align")
      .setDesc("Use $$\\begin{align} ... \\end{align}$$ for simple display math blocks.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.wrapSimpleDisplayMathInAlign).onChange(async (value) => {
          this.plugin.settings.wrapSimpleDisplayMathInAlign = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Normalize list markers")
      .setDesc("Use '-' for unordered lists and preserve ordered list numbers while normalizing ')' to '.'.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.normalizeListMarkers).onChange(async (value) => {
          this.plugin.settings.normalizeListMarkers = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Normalize absolute Wiki links")
      .setDesc("Convert absolute paths inside this vault to vault-relative Wiki links; preserve aliases and heading/block references. External paths stay unchanged.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.normalizeAbsoluteWikiLinks).onChange(async (value) => {
          this.plugin.settings.normalizeAbsoluteWikiLinks = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Normalize absolute Markdown links")
      .setDesc("Convert absolute paths inside this vault to paths relative to the current note. Preserve labels, titles and anchors; leave external paths unchanged.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.normalizeAbsoluteMarkdownLinks).onChange(async (value) => {
          this.plugin.settings.normalizeAbsoluteMarkdownLinks = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Capitalize sentence starts")
      .setDesc("Capitalize lowercase English sentence starts in prose while leaving list-item starts unchanged.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.capitalizeSentenceStarts).onChange(async (value) => {
          this.plugin.settings.capitalizeSentenceStarts = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Capitalize title words")
      .setDesc("Capitalize English major words in Markdown headings while preserving math and technical notation.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.capitalizeTitleWords).onChange(async (value) => {
          this.plugin.settings.capitalizeTitleWords = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Join prose paragraph lines")
      .setDesc("Join soft-wrapped prose into one source line while preserving blank-line paragraph breaks.")
      .addToggle((toggle) => {
        toggle.setValue(this.plugin.settings.joinProseLines).onChange(async (value) => {
          this.plugin.settings.joinProseLines = value;
          await this.plugin.saveSettings();
        });
      });

    new Setting(containerEl)
      .setName("Maximum consecutive blank lines")
      .setDesc("Blank lines are compressed outside frontmatter, code blocks, and math blocks.")
      .addText((text) => {
        text.setValue(String(this.plugin.settings.maxConsecutiveBlankLines)).onChange(async (value) => {
          const parsed = Number.parseInt(value, 10);
          if (Number.isFinite(parsed) && parsed >= 0) {
            this.plugin.settings.maxConsecutiveBlankLines = parsed;
            await this.plugin.saveSettings();
          }
        });
      });
  }
}
