// SPDX-License-Identifier: LicenseRef-Fan-Module-1.0
// Copyright (c) 2026 Mark Benson. Fan Module Source Licence 1.0 (LICENSE-FAN-MODULE.md): Congress of Vienna in Vassal
// or CyberBoard only, within GMT Games' Fan Creation Policy, free of charge; no ports, no commercial use.
package cov;

import VASSAL.build.AbstractBuildable;
import VASSAL.build.Buildable;

/**
 * The module's own code hook: a component of the module (buildFile.xml, {@code <cov.CongressOfVienna/>}) with no
 * settings. When the module loads it puts the standard About in place (vassal-base vbase.about and vbase.vassalfix):
 * Help &gt; About on Windows and Linux, the application menu's About on a Mac, where the Dock also shows the module.
 */
public final class CongressOfVienna extends AbstractBuildable {
  @Override public String[] getAttributeNames() { return new String[0]; }
  @Override public void setAttribute(String key, Object value) { }
  @Override public String getAttributeValueString(String key) { return null; }

  @Override
  public void addTo(Buildable parent) {
    vbase.vassalfix.VassalFix.install(CovAbout::show);
  }
}
