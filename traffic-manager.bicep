
targetScope = 'resourceGroup'

resource trafficManager 'Microsoft.Network/trafficManagerProfiles@2022-04-01' = {
  name: 'emerald-tm-global'
  location: 'global'
  properties: {
    profileStatus: 'Disabled'
    trafficRoutingMethod: 'Priority'
    dnsConfig: {
      relativeName: 'emerald-tm-global'
      ttl: 30
    }
    monitorConfig: {
      protocol: 'HTTPS'
      port: 443
      path: '/health'
      intervalInSeconds: 30
      timeoutInSeconds: 10
      toleratedNumberOfFailures: 3
    }
  }
}
