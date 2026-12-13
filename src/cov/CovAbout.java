// SPDX-License-Identifier: LicenseRef-Fan-Module-1.0
// Copyright (c) 2026 Mark Benson. Fan Module Source Licence 1.0 (LICENSE-FAN-MODULE.md): Congress of Vienna in Vassal
// or CyberBoard only, within GMT Games' Fan Creation Policy, free of charge; no ports, no commercial use.
package cov;

import java.awt.Color;
import java.awt.Font;
import java.awt.FontMetrics;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.image.BufferedImage;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;

import VASSAL.build.GameModule;
import vbase.about.About;
import vbase.about.Box;

/**
 * The About window (vassal-base docs/about.md; Mark, 2026-12-13, the standard for every module of a published game):
 * the box art with the module's version under it, the heading, GMT Games' notice with its Fan Creation Policy linked,
 * and Credits, Find a copy, Licence, Privacy and Close. Clicking the box opens its page at GMT Games.
 */
final class CovAbout {
  private CovAbout() { }

  static final String GAME = "Congress of Vienna";
  /** The game's designer as the rule book credits him (system design: Mark Herman). */
  static final String DESIGNER = "Frank Esparrago";
  static final String PUBLISHER = "GMT Games";
  static final String POLICY_NAME = "Fan Creation Policy";
  static final String POLICY_URL = "https://www.gmtgames.com/t-licensing.aspx";
  /** The game's page at GMT Games (About &gt; Find a copy, and a click on the box). */
  static final String FIND_COPY = "https://www.gmtgames.com/p-1167-congress-of-vienna-2nd-printing.aspx";
  /** The box art (the Congress of Vienna cover, with its title). */
  static final String BOX_ART = "Splash-small.jpg";
  /** The Privacy page's date: change it with its text. */
  static final String PRIVACY_UPDATED = "13 December 2026";

  static void show() { About.show(null, spec()); }

  static About.Spec spec() {
    final GameModule gm = GameModule.getGameModule();
    final BufferedImage picture = picture(About.image(BOX_ART), gm.getGameVersion());
    final About.Spec s = new About.Spec()
      .name(gm.getLocalizedGameName())
      .picture(picture)
      .heading(About.heading(DESIGNER, GAME))
      .notice(About.notice(PUBLISHER, POLICY_NAME, POLICY_URL, GAME, DESIGNER))
      .credits(text("CREDITS.txt"))
      .findCopy(FIND_COPY)
      .licence(raw("LICENSE.txt"))
      .privacy(privacy());
    if (picture != null) {
      s.box(Box.rect(0, 0, picture.getWidth(), picture.getHeight() - STRIP, FIND_COPY, GAME + " at GMT Games"));
    }
    return s;
  }

  /** Height of the band under the box art that carries the version. */
  static final int STRIP = 30;

  /** The box art (it carries the game's title) with "Version x" in a band under it: no other words. */
  static BufferedImage picture(BufferedImage art, String version) {
    if (art == null) return null;
    final int w = art.getWidth(), h = art.getHeight();
    final BufferedImage img = new BufferedImage(w, h + STRIP, BufferedImage.TYPE_INT_RGB);
    final Graphics2D g = img.createGraphics();
    try {
      g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
      g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
      g.drawImage(art, 0, 0, null);
      g.setColor(new Color(0x2b2b2b));
      g.fillRect(0, h, w, STRIP);
      g.setColor(new Color(0xE8D9A8));
      g.setFont(new Font(Font.SERIF, Font.PLAIN, 17));
      final String t = "Version " + (version == null ? "" : version);
      final FontMetrics fm = g.getFontMetrics();
      g.drawString(t, (w - fm.stringWidth(t)) / 2, h + (STRIP + fm.getAscent() - fm.getDescent()) / 2);
    }
    finally {
      g.dispose();
    }
    return img;
  }

  /**
   * The Privacy page: only what this module does. It sends nothing itself and uses no server of ours; Help &gt; Report
   * an Issue opens GitHub's issue form in the player's browser.
   */
  static String privacy() {
    return p("This module is made by Mark Benson and Fredrik Lindner. It sends nothing itself and uses no server of ours.")
      + h("Reporting a problem")
      + p("Help &gt; Report an Issue opens a form on GitHub in your browser, with the module's version and your computer's "
        + "details filled in. Nothing is sent until you submit it there. Issues on GitHub are public, and you need a "
        + "GitHub account to open one. Anything you attach, such as a saved game or log (which hold the players' Vassal "
        + "names and chat), is public too.")
      + h("How it is used")
      + p("Nothing is ever sold. What you report is used only to fix and improve the module.")
      + h("Your data")
      + p("Questions about information held about you? Ask through Help &gt; Report an Issue. This is a contact point "
        + "only, with no promise to remove data: requesters can't be verified, and game records are shared between players.")
      + "<p><i>Last updated: " + PRIVACY_UPDATED + ".</i></p>";
  }

  private static String h(String s) { return "<h3 style='margin:12px 0 2px 0'>" + s + "</h3>"; }

  private static String p(String s) { return "<p style='margin:0'>" + s + "</p>"; }

  /** A text file of the module, or null. */
  static String raw(String file) {
    try (InputStream in = GameModule.getGameModule().getDataArchive().getInputStream(file)) {
      return new String(in.readAllBytes(), StandardCharsets.UTF_8);
    }
    catch (Exception e) {
      return null;
    }
  }

  /** A text file of the module as HTML paragraphs, or null. */
  static String text(String file) {
    final String t = raw(file);
    if (t == null) return null;
    final StringBuilder b = new StringBuilder();
    for (final String para : t.replace("\r", "").trim().split("\n\\s*\n")) {
      b.append("<p>").append(para.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")).append("</p>");
    }
    return b.toString();
  }
}
