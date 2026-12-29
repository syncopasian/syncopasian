var syncopasianApp = angular.module('syncopasian', ['ui.router']);

syncopasianApp.config(['$interpolateProvider', function($interpolateProvider) {
  $interpolateProvider.startSymbol('{a');
  $interpolateProvider.endSymbol('a}');
}]);

syncopasianApp.config([
  '$stateProvider',
  '$urlRouterProvider',
  '$locationProvider',
  function($stateProvider, $urlRouterProvider, $locationProvider) {

    $locationProvider.html5Mode(true);

    $stateProvider
      .state('home', {
        url: '/',
        templateUrl: '/partials/home'
      })
      .state('about', {
        url: '/about',
        templateUrl: '/partials/about'
      })
      .state('current-members', {
        url: '/current-members',
        templateUrl: '/partials/current-members'
      })
      .state('alumni', {
        url: '/alumni',
        templateUrl: '/partials/alumni'
      })
      .state('gallery', {
        url: '/gallery',
        templateUrl: '/partials/gallery'
      })
      .state('news', {
        url: '/news',
        templateUrl: '/partials/news'
      })
      .state('auditions', {
        url: '/auditions',
        templateUrl: '/partials/auditions'
      })
      .state('contact', {
        url: '/contact',
        templateUrl: '/partials/contact'
      })
      .state('discography', {
        url: '/discography',
        templateUrl: '/partials/discography'
      });

    $urlRouterProvider.otherwise('/');
  }
]);

syncopasianApp.factory('membersFactory', ['$http', function($http) {
  return {
    get: function () {
      return $http.get('data/members.json');
    }
  };
}]);

syncopasianApp.controller('MemberListController', ['$scope', 'membersFactory', function MemberListController($scope, membersFactory) {
  membersFactory.get().then(function (l) {
    $scope.members = l.data;
  });
}]);

syncopasianApp.controller('ShowAuditionController', function($scope) {
  $scope.show = false;
});
