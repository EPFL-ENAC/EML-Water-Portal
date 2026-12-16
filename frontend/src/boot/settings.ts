import { defineBoot } from '@quasar/app-vite'
import { useSettingsStore } from '@/stores/settings';

export default defineBoot(() => {
  const settingsStore = useSettingsStore();
  settingsStore.initSettings();
});
