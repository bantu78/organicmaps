#include "copyright_label.hpp"
#include "drape_gui.hpp"
#include "gui_text.hpp"

#include "drape_frontend/animation/opacity_animation.hpp"
#include "drape_frontend/animation_constants.hpp"
#include "drape_frontend/batcher_bucket.hpp"

#include <functional>
#include <optional>
#include <utility>

namespace gui
{
namespace
{
class CopyrightHandle : public StaticLabelHandle
{
  using TBase = StaticLabelHandle;

public:
  CopyrightHandle(uint32_t id, ref_ptr<dp::TextureManager> textureManager, dp::Anchor anchor, m2::PointF const & pivot,
                  dp::TGlyphs && glyphs)
    : TBase(id, textureManager, anchor, pivot, std::move(glyphs))
  {
    SetIsVisible(true);
  }

  bool Update(ScreenBase const & screen) override
  {
    if (!IsVisible())
      return false;

    if (!TBase::Update(screen))
      return false;

    auto & gui = DrapeGui::Instance();
    if (!gui.IsCopyrightActive())
    {
      SetIsVisible(false);
      return false;
    }

    if (gui.GetCopyrightState() == DrapeGui::CopyrightState::Fading)
    {
      if (!m_animation)
        m_animation.emplace(df::kOverlayFadeTimeSec, 1.0, 0.0);

      if (m_animation->IsFinished())
      {
        gui.SetCopyrightState(DrapeGui::CopyrightState::Hidden);
        SetIsVisible(false);
        return false;
      }
      m_params.m_opacity = static_cast<float>(m_animation->GetOpacity());
    }
    return true;
  }

private:
  std::optional<df::OpacityAnimation> m_animation;
};
}  // namespace

CopyrightLabel::CopyrightLabel(Position const & position) : TBase(position) {}

drape_ptr<ShapeRenderer> CopyrightLabel::Draw(ref_ptr<dp::GraphicsContext> /*context*/,
                                              ref_ptr<dp::TextureManager> /*tex*/) const
{
  // Map attribution is available in the app's copyright information page.
  // Keep the map canvas free of provider branding and attribution text.
  return {};
}
}  // namespace gui
