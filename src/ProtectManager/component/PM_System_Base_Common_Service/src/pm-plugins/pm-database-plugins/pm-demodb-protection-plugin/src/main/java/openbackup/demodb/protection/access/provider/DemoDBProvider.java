package openbackup.demodb.protection.access.provider;
 
import lombok.extern.slf4j.Slf4j;
import openbackup.data.access.framework.core.manager.ProviderManager;
import openbackup.data.protection.access.provider.sdk.plugin.PluginConfigManager;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.database.base.plugin.provider.DatabaseEnvironmentProvider;
 
import org.springframework.stereotype.Component;
 
@Slf4j
@Component
public class DemoDBProvider extends DatabaseEnvironmentProvider {
 
    /**
     * 构造方法
     *
     * @param providerManager provider管理器
     * @param pluginConfigManager 插件配置管理器
     * @param resourceService 资源服务
     */
    public DemoDBProvider(ProviderManager providerManager, PluginConfigManager pluginConfigManager,
        ResourceService resourceService) {
        super(providerManager, pluginConfigManager);
    }
 
    @Override
    public boolean applicable(String resourceSubType) {
        return ResourceSubTypeEnum.DEMODB.getType().equals(resourceSubType);
    }
 
    @Override
    public void register(ProtectedEnvironment environment) {
        log.info("start to check demo single node: {}.", environment.getName());
    }
 
}